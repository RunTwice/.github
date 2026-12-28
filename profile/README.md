<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RunTwice/.github/main/assets/runtwice-logo-dark.svg">
    <img alt="RunTwice" src="https://raw.githubusercontent.com/RunTwice/.github/main/assets/runtwice-logo-light.svg" width="220">
  </picture>
</p>

# AI speeds up coding. Can verification keep up?

A coding agent can write a fix and its tests in one turn. Both can share the same mistaken assumption. When CI goes green, a reviewer still needs to know **whether the new test would have failed before the fix**.

RunTwice builds open-source tools that help developers and coding agents answer that question. Start with what could go wrong, choose a test that exercises it, and compare the outcome with the behavior you expect.

## Which tool do I need?

| What you want to verify | Start here | See it in action |
| --- | --- | --- |
| Would my tests catch a specific regression? | [**runtwice**](https://github.com/RunTwice/runtwice) · test selection and targeted mutation testing | [A discount bug that slips past two passing checks](https://github.com/RunTwice/runtwice/blob/main/examples/01-catch-a-real-bug/README.md) |
| Did my simulation actually check the results and trigger the faults I required? | [**runtwice audit**](https://github.com/RunTwice/runtwice/blob/main/docs/audit.md) · simulation reports | [200 passing runs, zero independent checks](https://github.com/RunTwice/runtwice/blob/main/examples/02-reject-a-false-green/README.md) |
| Can two threads break a rule even when each access holds a lock? | [**racepin**](https://github.com/RunTwice/racepin) · reproduce a suspected race condition in a Linux x86_64 binary without recompiling | [Two withdrawals of 80 leave a balance of −60](https://github.com/RunTwice/racepin/blob/main/examples/01-cpp-check-then-act/README.md) |
| Does my recovery fix survive the same crash? | [**subsim**](https://github.com/RunTwice/subsim) · deterministic simulation testing for C++17 modules | [Replay a torn write against both versions of a write-ahead log](https://github.com/RunTwice/subsim/blob/main/examples/wal_kv/README.md) |

## Try a test that misses a bug

Orders of 100 or more get 10% off. Tests for 50 and 200 still pass if someone changes `>= 100` to `> 100`. At exactly 100, the customer now pays 100 instead of 90.

Try it with Git, [uv](https://docs.astral.sh/uv/) and Python 3.10+.

```sh
uv tool install git+https://github.com/RunTwice/runtwice.git@v0.3.0
runtwice patches --demo
```

Both suites pass against the original code. Only the second catches the injected bug. The demo uses temporary files and needs no project setup.

[runtwice site](https://runtwice.github.io/runtwice/) · [racepin site](https://runtwice.github.io/racepin/) · [subsim site](https://runtwice.github.io/subsim/) · [PR review example](https://github.com/RunTwice/runtwice/blob/main/docs/agent-review.md) · [Verification benchmark](https://github.com/RunTwice/runtwice/blob/main/benchmarks/README.md)

## What to ask a coding agent before merging

> Pick the most important behavior this change could break. Show me a test that fails for that reason on the broken version and passes with the fix. Tell me which cases you left untested.

Use your project's own tests first. The [verification playbooks](https://github.com/RunTwice/runtwice#verification-map) help you choose a technique when those tests leave a gap. Each RunTwice tool works independently.

| Project | Releases and checks | For coding agents |
| --- | --- | --- |
| runtwice | [Releases](https://github.com/RunTwice/runtwice/releases) · [CI](https://github.com/RunTwice/runtwice/actions/workflows/ci.yml) | [llms.txt](https://github.com/RunTwice/runtwice/blob/main/llms.txt) · [SKILL.md](https://github.com/RunTwice/runtwice/blob/main/skills/runtwice/SKILL.md) |
| racepin | [Releases](https://github.com/RunTwice/racepin/releases) · [CI](https://github.com/RunTwice/racepin/actions/workflows/ci.yml) | [llms.txt](https://github.com/RunTwice/racepin/blob/main/llms.txt) · [SKILL.md](https://github.com/RunTwice/racepin/blob/main/skills/racepin/SKILL.md) |
| subsim | [Releases](https://github.com/RunTwice/subsim/releases) · [CI](https://github.com/RunTwice/subsim/actions/workflows/ci.yml) | [llms.txt](https://github.com/RunTwice/subsim/blob/main/llms.txt) · [SKILL.md](https://github.com/RunTwice/subsim/blob/main/skills/subsim/SKILL.md) |

**Once to reproduce. Twice to verify.**

[Share a bug that passing tests missed](https://github.com/RunTwice/.github/issues/new?template=verification_case.yml) · [Brand & design system](https://github.com/RunTwice/.github/blob/main/BRAND.md) · [Contribute](https://github.com/RunTwice/.github/blob/main/CONTRIBUTING.md) · [Maintenance policy](https://github.com/RunTwice/.github/blob/main/MAINTAINERS.md)
