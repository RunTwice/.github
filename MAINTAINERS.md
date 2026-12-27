# RunTwice Maintenance Policy

`RunTwice` maintains three independent verification tools under one quality bar:

> **Once to reproduce. Twice to verify.**  
> Every PASS must carry evidence that the check actually exercised real code, and every failure must be reproducible.

## Scope & Support

- We maintain the **latest published release** of each repository and its explicitly declared platforms.
- Priority order: install/packaging failures → false-green or wrong verdicts → crashes/corruption → regressions → documentation fixes → new features.
- No response SLA, custom integration work, or unbounded platform support is promised.
- New features require a concrete failure mode, an acceptance criterion, and a clear maintenance cost.

## Anti-False-Green Contract

| Repository | What must never silently pass |
| --- | --- |
| [`RunTwice/runtwice`](https://github.com/RunTwice/runtwice) | Broken/unapplied fault patch, syntax error counted as killed, or unexecuted test suite |
| [`RunTwice/racepin`](https://github.com/RunTwice/racepin) | Target breakpoint never hit while the program exits `0` (`verdict: "not_triggered"`) |
| [`RunTwice/subsim`](https://github.com/RunTwice/subsim) | Header shadowing, zero included SUT files, zero `oracle_checks`, or zero injected faults with `--require-faults` |

## Issue Triage

Use the form that describes the contribution.

- **Verification case** — minimal public example, expected behavior, test gap, reproduction steps and reuse terms.

- **Bug report**: version, environment, minimal reproduction, expected vs. actual output/receipt.
- **Feature request**: real problem and why existing tools fall short.
- **Documentation**: broken command, stale path, or unclear limitation.

Security issues go through [`SECURITY.md`](SECURITY.md). Issues missing required reproduction details are labeled `needs-info` and may be closed after 30 days without follow-up (always reopenable). Confirmed bugs are never auto-closed.

## Pull Request Rules

- Keep one short-lived branch per PR and merge via **Squash Merge** into `main`.
- Every PR uses [`.github/PULL_REQUEST_TEMPLATE.md`](.github/PULL_REQUEST_TEMPLATE.md) (`Problem`, `Change`, `Verification`, `Compatibility impact`) and must pass the repository's `ci-gate` check.
- Reject unverified AI-generated diffs, speculative refactors, and unnecessary runtime dependencies.
- PR CI workflows run with `contents: read` permissions only.

## Versioning & Releases

- Each repository uses **independent SemVer** (do not force lockstep version numbers).
- While on `0.x`: patch releases preserve CLI flags, exit codes, and JSON receipt schemas; minor releases document any breaking changes and migration notes.
- Tags are immutable—fix bad releases by shipping a new patch release.
- Verify the **actual release artifact** (wheel/sdist outside the source tree, or static binary against real examples) before publishing, and generate release notes automatically from merged PRs.

## Dependency Updates

- GitHub Actions updates run **monthly**, grouped into a single PR (`open-pull-requests-limit: 1`), and actions are pinned to commit SHAs.
- Ecosystem updates (Cargo/Python) are grouped for minor/patch noise reduction; breaking `0.x` minors and major bumps are evaluated manually to protect MSRV and stability.
- Security advisories stay enabled and take priority.

## Weekly Cadence (< 1 hour maintainer time)

| Task | Agent prepares | Maintainer decides | Time |
| --- | --- | --- | ---: |
| Issue triage & repro check | Draft classification & duplicates | Scope & labels | 10 min |
| Dependabot & CI anomalies | Failure root cause & candidate fix | Merge / defer / ignore | 10 min |
| High-value PR review | Diff summary, risks, test evidence | Approve & squash-merge | 20 min |
| Docs & release prep | Release notes & artifact check | Cut tag if ready | 10 min |
| Next week's single focus | Candidate shortlist | Pick one priority | 5 min |
| **Total** | | | **55 min** |
