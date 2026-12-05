# Project checks

Run the project-owned path and secret scan from the checkout root with `node scripts/ci/scan.mjs .`. Check the static review site with `node scripts/ci/site-check.mjs docs`. Both run on feature branches. The workflow publishes the main branch when it passes those checks.

The native simulations and the robot-limit screen run in the agent’s prepared local tooling. Their results are saved as evidence in `kickoff/`. Python 3.14 or later is required for the native runtime.

The public viewer uses snapshot frames from a full replay of the saved conceptual study. Use `node scripts/viewer-export.mjs FULL_CONCEPT_RESULTS.json` with that capture to update the published replay files. The exporter checks that the base matches agree with the study receipt. Open the viewer through HTTP, switch both candidates in all three contexts, and check playback, seeking, final scores and native event labels. Update the README still from the displayed concept envelope.
