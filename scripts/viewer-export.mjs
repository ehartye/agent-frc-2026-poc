import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { mkdir, readFile, writeFile } from 'node:fs/promises';
import path from 'node:path';

const [captureFile] = process.argv.slice(2);
if (!captureFile) throw Error('Usage: node scripts/viewer-export.mjs FULL_CONCEPT_RESULTS.json');

const root = new URL('../', import.meta.url);
const source = file => new URL(file, root);
const read = async file => JSON.parse(await readFile(file, 'utf8'));
const published = await read(source('kickoff/concept-results.json'));
const captured = await read(path.resolve(captureFile));
const sha256 = data => createHash('sha256').update(data).digest('hex');
const study = await readFile(source('kickoff/concept-study.json'));
const studyDocument = JSON.parse(study);
assert.equal(captured.study.sha256, sha256(study), 'Capture the committed concept study');
assert.equal(published.study.sha256, captured.study.sha256);
assert.deepEqual(published.native, captured.native);
assert.deepEqual(published.contexts, captured.contexts);

const { rules, role } = published.native;
const caseName = /^[a-z][a-z0-9-]*$/;
const directory = source('docs/viewer/replays/');
await mkdir(directory, { recursive: true });
const write = (file, data) => writeFile(new URL(file, directory), JSON.stringify(data) + '\n');
const candidateSources = await Promise.all(published.concepts.map(async candidate => {
  assert.match(candidate.role, caseName);
  const model = await readFile(source('kickoff/' + candidate.file));
  const capture = captured.concepts.find(row => row.role === candidate.role);
  assert.equal(sha256(model), candidate.sha256);
  assert.equal(candidate.sha256, capture?.sha256);
  return { id: candidate.role, model: JSON.parse(model) };
}));
const contexts = [];
for (const context of published.contexts) {
  assert.match(context.id, caseName);
  const scenarioName = studyDocument.contexts.find(row => row.id === context.id)?.scenario;
  assert(scenarioName, 'Every published context needs its native field scenario');
  const scenario = await read(source('kickoff/' + scenarioName));
  const staged = scenario.supplies.filter(supply => supply.positions);
  const entries = scenario.supplies.filter(supply => supply.entry);
  assert.equal(entries.length, 2, 'Bind both native chute supplies');
  assert(staged.some(supply => supply.supply === 'supply.neutral-zone'), 'Use the CAD midfield staging in every replay');
  const cases = {};
  for (const candidate of candidateSources) {
    const isCase = cell => cell.context === context.id && cell.role === candidate.id;
    const current = published.comparison.cells.find(isCase)?.trials.find(row => row.sample === role.sample);
    const full = captured.comparison.cells.find(isCase)?.trials.find(row => row.sample === role.sample);
    assert(current && full, 'Capture the selected sample for every base candidate and context');
    assert.equal(full.status, 'complete');
    assert.deepEqual(current.score, full.score);
    assert.deepEqual(current.match.motion, full.match.motion);
    assert.deepEqual(current.match.referee, full.match.referee);
    const { match, score } = full;
    assert.equal(match.provenance.revision, rules.kernelRevision);
    assert.equal(Object.keys(match.frames[0].robots).length, 6);
    const opening = Object.entries(match.frames[0].pieces);
    for (const { key, positions } of staged) {
      const prefix = key.replaceAll(' ', '/') + '/';
      const samples = opening.filter(([id]) => id.startsWith(prefix));
      assert.equal(samples.length, positions.length, 'Opening inventory for ' + key);
      for (const [index, position] of positions.entries()) {
        assert.deepEqual(match.frames[0].pieces[prefix + (index + 1)].at.slice(0, 2), position,
          'Opening floor position from the CAD scenario at ' + key);
      }
    }
    const stagedIds = [];
    for (const { key, entry } of entries) {
      const prefix = key.replaceAll(' ', '/') + '/';
      const ids = entry.stagedAt.map((at,index) => {
        const id = prefix + (index+1);
        assert.deepEqual(match.frames[0].pieces[id].at, at, 'Opening staged centre for ' + id);
        return id;
      });
      stagedIds.push(...ids);
      const routeEvents = match.motion.events.filter(event => event.route === entry.route && event.piece?.startsWith(prefix));
      for (const operation of ['staff-release','staff-passage','landed']) {
        const count = routeEvents.filter(event => event.operation === operation);
        assert.deepEqual(count.map(event => event.piece), ids.slice(0,entry.releases.length),
          'Each scheduled piece must appear once in ' + operation + ' for ' + key);
      }
      assert.deepEqual(routeEvents.filter(event=>event.operation==='staff-release').map(event=>event.t),
        entry.releases.map(release=>Number(release.t.toFixed(9))), 'Use the matched release schedule for ' + key);
    }
    const reading = match.referee.readings.find(row => row.reading === match.modeledReading);
    const file = context.id + '-' + candidate.id + '.json';
    await write(file, {
      frames: match.frames,
      stagedIds,
      events: match.motion.events,
      assessedEvents: reading.events,
      score,
      motionEnd: match.motionEnd,
      observationHorizon: match.observationHorizon,
    });
    cases[candidate.id] = file;
  }
  contexts.push({ ...context, cases });
}
await write('index.json', {
  kernelRevision: rules.kernelRevision,
  season: rules.season,
  role: { robot: role.focalRobot, window: role.matchWindowS },
  concepts: candidateSources,
  contexts,
});
console.log('Published native snapshot playback for ' + contexts.length + ' contexts and ' + candidateSources.length + ' concepts.');
