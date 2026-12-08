// Run an agent-frc/concept-study@2 through Agent FRC's own play and analysis code, sharded for parallel play.
//
// Why this exists: on 2026 every trial is "open" (judge-only undecided referee observations), so concept:study
// withholds its ranking, competitive ranges and break-evens even though every paid score is complete. This script
// reuses the plugin's expandConceptStudy, its evaluator scripts/concept_study_eval.py and analyzeTournament unchanged,
// plays one context x seed x candidate chunk per process, fills each cell's margin from its trial's complete paid score, and treats every
// context x seed as one paired context for the native analysis. It adds bootstrap intervals and per-context spread,
// which the plugin does not compute. Logged as agent-frc friction: agent-frc-break-even-unreachable-2026 and
// agent-frc-partner-versatility-sweep.
//
//   node native_shards.mjs run     --plugin PLUGIN --study STUDY.json --out RESULTS.json [--workers N]
//   node native_shards.mjs play    --plugin PLUGIN --study STUDY.json --context ID --seed N --roles A,B --out SHARD.json
//   node native_shards.mjs analyze --plugin PLUGIN --study STUDY.json --shards DIR --out RESULTS.json
// Set PYTHON to the prepared game runtime interpreter. Run from the project root.
import {readFileSync, writeFileSync, mkdirSync, readdirSync, existsSync} from 'node:fs';
import {createHash} from 'node:crypto';
import {spawn} from 'node:child_process';
import path from 'node:path';
import {pathToFileURL, fileURLToPath} from 'node:url';

const args = process.argv.slice(2), cmd = args[0];
const opt = (name, dflt) => { const i = args.indexOf('--' + name); return i >= 0 ? args[i + 1] : dflt; };
const plugin = path.resolve(opt('plugin')), studyPath = path.resolve(opt('study'));
const load = async rel => import(pathToFileURL(path.join(plugin, 'scripts', rel)).href);
const study = JSON.parse(readFileSync(studyPath, 'utf8'));
const studyDir = path.dirname(studyPath);
const sha = file => createHash('sha256').update(readFileSync(file)).digest('hex');

function documents() {
  const docs = new Map();
  for (const role of study.roles) {
    const file = path.resolve(studyDir, role.concept.file);
    if (sha(file) !== role.concept.sha256) throw Error('stale pin: ' + role.concept.file);
    docs.set(role.id, JSON.parse(readFileSync(file, 'utf8')));
  }
  return docs;
}

function candidates(expansion, docs) {
  const behavior = id => { const r = study.roles.find(x => x.id === id); return r?.behavior ? path.resolve(studyDir, r.behavior.file) : null; };
  return [
    ...expansion.baseRoles.map(r => ({id: r.id, conceptDoc: docs.get(r.id), behaviorPath: behavior(r.id)})),
    ...expansion.variants.filter(v => v.status === 'ok').map(v => ({id: v.id, conceptDoc: v.document, behaviorPath: behavior(v.baseRole)})),
  ];
}

// One context x seed x candidate chunk through the plugin's own evaluator, scripts/concept_study_eval.py, built the
// way compareKernelConcepts builds its request but without its 300 s spawnSync timeout (agent-frc-concept-study-eval-timeout).
async function play() {
  const {expandConceptStudy} = await load('concept-study.mjs');
  const contextId = opt('context'), seed = Number(opt('seed')), ids = opt('roles').split(',');
  const ctx = study.contexts.find(c => c.id === contextId);
  if (!ctx) throw Error('unknown context ' + contextId);
  const docs = documents();
  const expansion = expandConceptStudy(study, docs);
  const cands = candidates(expansion, docs).filter(c => ids.includes(c.id));
  const request = {studyId: study.id, side: study.side, mode: study.mode ?? 'kinematic', seconds: study.seconds ?? null, seeds: [seed],
    contexts: [{id: ctx.id, basis: ctx.basis, scenarioPath: path.resolve(studyDir, ctx.scenario), slot: ctx.slot,
      ecosystemPath: ctx.ecosystem ? path.resolve(studyDir, ctx.ecosystem.file) : null, mirrorSlots: ctx.mirrorSlot ? [ctx.mirrorSlot] : []}],
    candidates: cands};
  if (ctx.ecosystem && sha(request.contexts[0].ecosystemPath) !== ctx.ecosystem.sha256) throw Error('stale ecosystem pin ' + ctx.ecosystem.file);
  const reqFile = opt('out') + '.request.json';
  writeFileSync(reqFile, JSON.stringify(request));
  const t0 = Date.now();
  const stdout = await new Promise((res, rej) => {
    const p = spawn(process.env.PYTHON, ['-B', path.join(plugin, 'scripts', 'concept_study_eval.py'), 'evaluate', '--request', reqFile],
      {stdio: ['ignore', 'pipe', 'pipe']});
    let out = '', err = ''; p.stdout.on('data', d => { out += d; }); p.stderr.on('data', d => { err += d; });
    p.on('close', c => (c ? rej(Error('evaluator exited ' + c + ': ' + err.slice(-600))) : res(out)));
  });
  const ev = JSON.parse(stdout);
  const cells = ev.cells.map(c => {
    const t = c.trials[0];
    return {role: c.role, context: c.context, seed, blue: t.score?.blue ?? null, red: t.score?.red ?? null,
      margin: t.score ? t.score.blue - t.score.red : null, trialStatus: t.status, violations: t.violationCount};
  });
  writeFileSync(opt('out'), JSON.stringify({context: contextId, seed, roles: ids, elapsedS: (Date.now() - t0) / 1000, cells}, null, 1) + '\n');
}

async function run() {
  const workers = Number(opt('workers', 8)), dir = path.join(path.dirname(path.resolve(opt('out'))), 'shards-' + study.id);
  mkdirSync(dir, {recursive: true});
  const {expandConceptStudy} = await load('concept-study.mjs');
  const docs = documents(), ids = candidates(expandConceptStudy(study, docs), docs).map(c => c.id);
  const chunk = Number(opt('chunk', 3)), groups = [];
  for (let i = 0; i < ids.length; i += chunk) groups.push(ids.slice(i, i + chunk));
  const jobs = study.contexts.flatMap(c => (study.seeds ?? [1]).flatMap(s => groups.map((g, gi) => ({context: c.id, seed: s, roles: g, gi}))))
    .filter(j => !existsSync(path.join(dir, `${j.context}__s${j.seed}__g${j.gi}.json`)));
  const self = fileURLToPath(import.meta.url);
  let next = 0, failed = 0;
  const t0 = Date.now();
  await Promise.all(Array.from({length: Math.min(workers, jobs.length)}, async () => {
    while (next < jobs.length) {
      const j = jobs[next++];
      const out = path.join(dir, `${j.context}__s${j.seed}__g${j.gi}.json`);
      const code = await new Promise(res => {
        const p = spawn(process.execPath, [self, 'play', '--plugin', plugin, '--study', studyPath, '--context', j.context,
          '--seed', String(j.seed), '--roles', j.roles.join(','), '--out', out], {stdio: ['ignore', 'ignore', 'pipe']});
        let err = ''; p.stderr.on('data', d => { err += d; });
        p.on('close', c => { if (c) console.error(`shard ${j.context} s${j.seed} failed: ${err.slice(-400)}`); res(c); });
      });
      if (code) failed++;
    }
  }));
  console.log(JSON.stringify({study: study.id, shardsPlayed: jobs.length, failed, wallClockS: (Date.now() - t0) / 1000}));
  if (!failed) await analyze(dir);
}

function quantile(xs, q) { const s = [...xs].sort((a, b) => a - b); return s[Math.min(s.length - 1, Math.max(0, Math.round(q * (s.length - 1))))]; }

async function analyze(dirArg) {
  const {analyzeTournament, betterDirection} = await load('concept-tournament.mjs');
  const {expandConceptStudy} = await load('concept-study.mjs');
  const dir = dirArg ?? path.resolve(opt('shards'));
  const shards = readdirSync(dir).filter(f => /__g\d+\.json$/.test(f)).map(f => JSON.parse(readFileSync(path.join(dir, f), 'utf8')));
  const expansion = expandConceptStudy(study, documents());
  const axes = expansion.axes, variants = expansion.variants.map(({document, ...v}) => v);
  const ctxIds = [...new Set(shards.map(s => `${s.context}/s${s.seed}`))].sort();
  const cells = shards.flatMap(s => s.cells.map(c => ({role: c.role, context: `${s.context}/s${s.seed}`, margin: c.margin})));
  const native = ctxs => analyzeTournament({baseRoles: expansion.baseRoles, contexts: ctxs.map(id => ({id})),
    cells: cells.filter(c => ctxs.includes(c.context)), axes, variants});
  const main = native(ctxIds);
  // Bootstrap over paired contexts (context x seed): resample with replacement and rerun the native analysis.
  const B = Number(opt('bootstrap', 400)); let rng = 12345;
  const rand = () => (rng = (rng * 1103515245 + 12345) % 2147483648) / 2147483648;
  const boots = [];
  for (let b = 0; b < B; b++) {
    const pick = ctxIds.map(() => ctxIds[Math.floor(rand() * ctxIds.length)]);
    const renamed = pick.map((id, i) => `${id}#${i}`);
    const bc = pick.flatMap((id, i) => cells.filter(c => c.context === id).map(c => ({...c, context: renamed[i]})));
    boots.push(analyzeTournament({baseRoles: expansion.baseRoles, contexts: renamed.map(id => ({id})), cells: bc, axes, variants}));
  }
  const intervals = main.competitiveRanges.map((r, i) => {
    const vals = side => boots.map(b => b.competitiveRanges[i]).map(x => x.overtakes?.[side] ?? x.breakEven?.[side] ?? null);
    const share = side => { const v = vals(side); return {nullShare: v.filter(x => x === null).length / v.length,
      p10: quantile(v.filter(x => x !== null), 0.1) ?? null, p90: quantile(v.filter(x => x !== null), 0.9) ?? null}; };
    return {baseRole: r.baseRole, pointer: r.pointer, betterDirection: betterDirection(r.pointer), low: share('low'), high: share('high'),
      competitiveAtBaseShare: boots.filter(b => b.competitiveRanges[i].competitiveAtBase).length / B};
  });
  // Per study context (across seeds) and spread across contexts, for each base role.
  const studyCtx = [...new Set(shards.map(s => s.context))].sort();
  const byContext = Object.fromEntries(expansion.baseRoles.map(r => {
    const means = Object.fromEntries(studyCtx.map(c => {
      const m = cells.filter(x => x.role === r.id && x.context.startsWith(c + '/s')).map(x => x.margin);
      return [c, +(m.reduce((a, b) => a + b, 0) / m.length).toFixed(1)];
    }));
    const v = Object.values(means), mean = v.reduce((a, b) => a + b, 0) / v.length;
    const sd = Math.sqrt(v.reduce((a, b) => a + (b - mean) ** 2, 0) / Math.max(1, v.length - 1));
    return [r.id, {means, meanAcross: +mean.toFixed(1), sdAcross: +sd.toFixed(1), min: Math.min(...v), max: Math.max(...v), range: +(Math.max(...v) - Math.min(...v)).toFixed(1)}];
  }));
  const out = {schema: 'agent-frc-2026-poc/native-shard-analysis@1', study: study.id, studySha256: sha(studyPath),
    plugin: 'agent-frc 0.165.0: expandConceptStudy, concept_study_eval.py evaluate, analyzeTournament (unchanged)', pairedContexts: ctxIds.length,
    note: 'Margins come from each trial\'s complete paid score; trials are "open" only for judge-only undecided observations.',
    native: main, bootstrap: {resamples: B, intervals}, byContext, cells};
  writeFileSync(path.resolve(opt('out')), JSON.stringify(out, null, 1) + '\n');
  console.log(JSON.stringify({leader: main.leader, ranking: main.ranking.map(r => [r.id, r.meanMargin, r.worstMargin])}));
}

const run_ = {play, run, analyze}[cmd];
if (!run_) { console.error('usage: run | play | analyze'); process.exit(2); }
await run_().catch(e => { console.error(e.stack ?? e.message); process.exit(1); });
