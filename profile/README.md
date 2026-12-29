<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RunTwice/.github/main/assets/runtwice-logo-dark.svg">
    <img alt="RunTwice" src="https://raw.githubusercontent.com/RunTwice/.github/main/assets/runtwice-logo-light.svg" width="220">
  </picture>
</p>

# AI speeds up coding. Can verification keep up?

RunTwice builds open-source testing tools for developers and coding agents. **Start with the tests you already have.** Choose what to run first, find a case the suite misses and turn it into a repeatable regression test.

A database change splits a stock update and its receipt into two commits. Normal orders pass. Retrying after the last commit also passes. Disconnect **between** the writes and a retry deducts the same item twice. [Replay the example in SQLite](https://github.com/RunTwice/runtwice/blob/main/examples/04-retry-after-commit/README.md).

## Try RunTwice on a change

From the project root with Git, [uv](https://docs.astral.sh/uv/) and Python 3.10+, install [RunTwice v0.4.0](https://github.com/RunTwice/runtwice/releases/tag/v0.4.0) and its project skill. Review local skill edits before reinstalling.

```sh
uv tool install git+https://github.com/RunTwice/runtwice.git@v0.4.0
runtwice map --install-skill
```

> Use RunTwice to review my change. Which existing check is most likely to catch a costly mistake early? Run it, explain the result and tell me what still needs CI.

The agent uses your project's own test runner. If a quick test answers the question, run it directly. For slower tests, [compare their cost with the risk each one covers](https://runtwice.github.io/runtwice/test-prioritization/). Keep required CI checks in place.

## What we measured

In a small SQLite experiment, Gemini put the first failing check at the front. We saved **0.43 seconds** of test execution and spent **25 seconds** asking for the order. [See when planning pays off](https://runtwice.github.io/runtwice/agent-test-order/) · [中文实测](https://runtwice.github.io/runtwice/zh-CN/agent-test-order/)

[Catch bugs that green tests miss](https://runtwice.github.io/runtwice/stronger-tests/) · [Check a fix on two revisions](https://runtwice.github.io/runtwice/verify-a-fix/) · [Replay a missing SQLite row](https://runtwice.github.io/runtwice/sqlite-pagination/)

## Choose a tool

| What is hard to test? | Start here | See it in action |
| --- | --- | --- |
| The full suite takes too long, or green tests miss regressions. | [**runtwice**](https://github.com/RunTwice/runtwice) · agent skill, 16 method cards and targeted mutation testing | [Why swapping two items changes the price](https://github.com/RunTwice/runtwice/blob/main/examples/03-order-independence/README.md) |
| Two threads sometimes break a rule even when each access holds a lock. | [**racepin**](https://github.com/RunTwice/racepin) · control thread order in a Linux x86_64 binary without recompiling | [Two withdrawals of 80 leave a balance of −60](https://github.com/RunTwice/racepin/blob/main/examples/01-cpp-check-then-act/README.md) |
| A recovery failure takes hours to reproduce. | [**subsim**](https://github.com/RunTwice/subsim) · deterministic simulation testing for C++17 modules | [Replay a torn write against both versions of a write-ahead log](https://github.com/RunTwice/subsim/blob/main/examples/wal_kv/README.md) |

Each tool works independently. The [simulation report checker](https://github.com/RunTwice/runtwice/blob/main/examples/02-reject-a-false-green/README.md) shows why 200 passing simulations can still leave a question open.

[Quickstart](https://runtwice.github.io/runtwice/) · [PR review example](https://github.com/RunTwice/runtwice/blob/main/docs/agent-review.md) · [Benchmarks](https://github.com/RunTwice/runtwice/blob/main/benchmarks/README.md)

| Project | Releases and checks | For coding agents |
| --- | --- | --- |
| runtwice | [Releases](https://github.com/RunTwice/runtwice/releases) · [CI](https://github.com/RunTwice/runtwice/actions/workflows/ci.yml) | [llms.txt](https://github.com/RunTwice/runtwice/blob/main/llms.txt) · [SKILL.md](https://github.com/RunTwice/runtwice/blob/main/skills/runtwice/SKILL.md) |
| racepin | [Releases](https://github.com/RunTwice/racepin/releases) · [CI](https://github.com/RunTwice/racepin/actions/workflows/ci.yml) | [llms.txt](https://github.com/RunTwice/racepin/blob/main/llms.txt) · [SKILL.md](https://github.com/RunTwice/racepin/blob/main/skills/racepin/SKILL.md) |
| subsim | [Releases](https://github.com/RunTwice/subsim/releases) · [CI](https://github.com/RunTwice/subsim/actions/workflows/ci.yml) | [llms.txt](https://github.com/RunTwice/subsim/blob/main/llms.txt) · [SKILL.md](https://github.com/RunTwice/subsim/blob/main/skills/subsim/SKILL.md) |

**Once to reproduce. Twice to verify.**

[Share a bug that passing tests missed](https://github.com/RunTwice/.github/issues/new?template=verification_case.yml) · [Brand & design system](https://github.com/RunTwice/.github/blob/main/BRAND.md) · [Contribute](https://github.com/RunTwice/.github/blob/main/CONTRIBUTING.md) · [Maintenance policy](https://github.com/RunTwice/.github/blob/main/MAINTAINERS.md)
