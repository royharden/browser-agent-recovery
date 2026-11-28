# browser-agent-recovery

A research harness for testing whether browser agents can recover from faults
using only visible page state. It is written in standard-library Python 3.12+ and
has no third-party dependencies. Playwright is loaded lazily and only when a
browser command needs it.

## What has been checked (2026-11-28)

- The package compiles under Python 3.12 (`python -m compileall src`).
- The `rlab` console entry point loads and lists its subcommands: `tasks`, `run`,
  `matrix`, `freeze`, `report`, `verify-report` and `admit`.
- `tests/test_durable_authority.py` passes (3 tests). It checks that a new process
  can reopen the SQLite authority file and read the committed items and effects,
  and that live mutation still refuses a restarted clock or a different epoch.

  ```
  PYTHONPATH=src python -m unittest discover -s tests
  ```

Nothing else has been run. No browser, matrix, solver or report run has
happened, and all model cells are **not yet measured**. Treat the rest of this
document as a description of source that has been written but not yet tested.

## Construction notes

M18 source construction. **Dirty Mode; runtime unverified.** This source is not
a qualified keyless instrument.

Fixed application source now includes an inherited-capability worker control loop,
public capture/action owner, typed browser-authority receipt IPC consumer and lazy
Playwright commands/projection. The operator supplies authenticated IPC and genuine
activation; canonical privileged isolation and runtime remain unqualified. Source
scheduling delegates to the fixed D3 facade with external admission and anchors.

The explicit browser-peer convenience composition now joins actual ordinary-event
recording, independent DOM installation observation, context-bound HTTP dispatch
and budgeted public-field preservation. It supplies no listener, authentication,
OS isolation, hard preemption or observed browser/HTTP qualification.

Trace/video capture is disabled by default. An explicit private operator policy
can capture through the existing Playwright bridge and retain typed private media
manifests; failures and deterministic paired-key success sampling affect references
only. No media has been generated or deleted, and no capture/quota/ACL qualification
is established by this source.

The standard-library Python 3.12+ foundation includes public contracts, a
transactional SQLite authority, original F1 order/F2 ticket/F3 delete development
adapters and HTML, visible-history verification, semantic re-resolution, and
bounded host recovery. Closed action/snapshot, browser-routing and scripted
solver source are part of the current construction package; their integration
and execution remain unverified. No sealed F4/FH implementation is included.

The rlab console entry point routes tasks, run, matrix, freeze, report,
verify-report, and admit. Fixture and canonical profile are defaults. Every
execution mode requires a genuine external admission PASS; missing producer or
operator anchors remains PENDING and FAIL skips every mode. The single-run
development backend is source only. Explicit `in_process_convenience` uses the
existing authority, development task and public scripted session; it qualifies
neither a real browser nor a sandbox. The fixed accepted admission producer is
loaded lazily with external anchors. Trusted embedding can compose
DevelopmentMatrixPort with the separately installed D3 provenance runner through
JoinedDevelopmentOrchestration; absent facade, input-bound admission or exact
prompt clearance refuses dispatch. Canonical hooks and source-freeze activation
remain unavailable. The CLI does not start a server or browser.
See [CLI source and deferred activation](docs/CLI.md),
[foundation interfaces](docs/INTERFACES.md), and [host recovery](docs/HOST-RECOVERY.md).

Reports use the provisional fixed evaluation.report operator facade outside
the distributable src/rlab wheel. An absent evaluator produces an unavailable
error. Report generation, verification, matrices and solvers have not been run.
Spec-bearing JSON and HTML are private operator artifacts; retain them outside
this product tree and out of actor observations/public demo bundles. Verification
requires independently trusted pins and expected-input digest anchors.

Apart from the durable-authority test above, runtime tests,
browser/worker isolation, trusted bridge installation, fault/lag qualification,
scoring, admission and joined producer/consumer validation remain deferred. No
dependency lock was generated, model called, key/account configured, server
started or artifact published.
Dependencies remain empty; no licence clearance is asserted. Independent
authorship/data admission, licence clearance and private oracle qualification
remain pending Roy; source construction does not mark these gates PASS.

Authoritative adopted plan: ../planning/promoted/PLAN-M18-v1.md. Coordination
and transcripts remain outside this product repository. The authority-owned
SQLite path must eventually be absolute and outside OneDrive.
