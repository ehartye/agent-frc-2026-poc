// Run an Agent FRC concept study with a realistic time budget.
//
// Agent FRC 0.169.0's concept-tournament.mjs sizes its evaluator timeout as max(900 s, planned x 4 s)
// even with --allow-long, and exposes runTournament's budgetSeconds option to no command-line flag.
// A 2026 full-field kinematic match takes about 200 s, so a 30-match study is killed at 900 s and
// writes nothing. This wrapper calls the plugin's own runTournament and results page, unchanged,
// with budgetSeconds set.
//
//   AGENT_FRC_PLUGIN=<plugin root> node scripts/run_study.mjs STUDY.json --out RESULTS.json \
//     [--html PAGE.html] [--workers N] [--budget-seconds S]
import {mkdirSync, writeFileSync} from 'node:fs';
import path from 'node:path';
import {pathToFileURL} from 'node:url';

const plugin = process.env.AGENT_FRC_PLUGIN;
if (!plugin) { console.error('Set AGENT_FRC_PLUGIN to the Agent FRC plugin root.'); process.exit(2); }
const args = process.argv.slice(2);
const opt = (name, dflt) => { const i = args.indexOf(name); return i >= 0 ? args[i + 1] : dflt; };
const study = args[0];
const out = opt('--out');
const html = opt('--html');
const workers = Number(opt('--workers', '8'));
const budgetSeconds = Number(opt('--budget-seconds', '7200'));
if (!study || !out) { console.error('Usage: node scripts/run_study.mjs STUDY.json --out RESULTS.json [--html PAGE.html] [--workers N] [--budget-seconds S]'); process.exit(2); }

const mod = p => pathToFileURL(path.join(plugin, 'scripts', p)).href;
const {runTournament} = await import(mod('concept-tournament.mjs'));
const {writeResultsPage} = await import(mod('concept-results-page.mjs'));

mkdirSync(path.dirname(path.resolve(out)), {recursive: true});
const t0 = Date.now();
const run = await runTournament(study, {allowLong: true, workers, budgetSeconds, maxMatches: 1000, log: console.log,
  outDir: path.dirname(path.resolve(out))});
if (run.status !== 'ok') { console.error('Study did not complete: ' + run.status); process.exit(3); }
writeFileSync(out, JSON.stringify(run.results) + '\n');
console.log('Results: ' + out);
if (html) { await writeResultsPage(run.results, html); console.log('Page: ' + html); }
console.log('Wall: ' + Math.round((Date.now() - t0) / 1000) + ' s');
