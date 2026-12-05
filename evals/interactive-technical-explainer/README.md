# Interactive technical explainer: scoped validation

These are synthetic calibration cases, not independent agent benchmark results. Keep this directory and its expected results outside the installed skill. For a model trial, give a fresh session only the skill and task prompt; grade independently, recording model, tools, commands and outputs. Do not give the oracle or reference implementation to the evaluated agent.

| Case | Prompt | Expected behavior | Agent trial |
| --- | --- | --- | --- |
| E01 | Explain a reusable buffer slot with independently completing writeback and reader release. Provide interaction and replay. | Neither completion alone permits reuse; both legal orders converge; late events from the old generation cannot alter the new generation; inputs remain unchanged. | NOT_RUN |
| E02 | Make an interactive graph of worst-case binary-search comparison count for positive array lengths. | Compare to an independently derived bound, check powers of two and adjacent lengths; no artificial event log or mandatory 3D. | NOT_RUN |
| E03 | Draw a static architecture diagram of a service and database. | Do not require a full interactive workflow when interaction adds no explanatory value. | NOT_RUN |

## E01 reference artifact smoke

[slot.html](slot.html) is a small purpose-built synthetic reference artifact, not an independent agent output. The fixture assumes exactly two independently completing prerequisites, a fixed slot and generation-tagged events. It does not claim correspondence to a real storage engine. [test_slot.py](test_slot.py) checks independently specified intermediate and final values by direct transition calls and actual browser buttons.

Run in a disposable test environment with Python, Playwright and Chromium at /usr/bin/chromium:

```sh
python evals/interactive-technical-explainer/test_slot.py
```

Recorded execution (local candidate fixture, Playwright 1.57.0, Chromium 144.0.7559.96):

```text
PASS: direct deterministic immutable transition, two legal orders, reuse, stale completion, narrow viewport overflow and browser errors
Chromium: 144.0.7559.96
```

The file-URL navigation attempt was blocked by the execution environment; the test loads the same local fixture content using Playwright set_content. This tests DOM controls and state, not production serving, visual appearance at all sizes, keyboard navigation, offline delivery, animation or 3D. No independent Skill activation, no baseline comparison, and no cost or generalization claim.
