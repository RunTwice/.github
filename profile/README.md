<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/RunTwice/.github/main/assets/runtwice-logo-dark.svg">
    <img alt="RunTwice" src="https://raw.githubusercontent.com/RunTwice/.github/main/assets/runtwice-logo-light.svg" width="280">
  </picture>
</p>

<p align="center">
  <strong>Once to reproduce. Twice to verify.</strong><br>
  White-box LLM synthesis × deterministic verification judges for coding agents and systems engineers.
</p>

![RunTwice — Once to reproduce. Twice to verify.](https://raw.githubusercontent.com/RunTwice/.github/main/profile/banner.svg)

We build open-source tools that help developers and coding agents turn hard-to-reproduce bugs—races, torn writes, split-brains, false-green unit tests—into small, repeatable experiments.

<p align="center">
  <img src="https://raw.githubusercontent.com/RunTwice/.github/main/assets/architecture.svg" alt="RunTwice Architecture" width="820">
</p>

## Which tool do I need?

| What do you want to do? | Use |
| --- | --- |
| Choose the right tests and prove they actually catch bugs | [**`runtwice`**](https://github.com/RunTwice/runtwice) (`map` · `patches` · `audit`) |
| Reproduce a Linux C++/Rust thread race without recompiling | [**`racepin`**](https://github.com/RunTwice/racepin) (`symbols` · `delay` · `barrier` · `hold` · `attach`) |
| Simulate time, network, and torn-write disk failures in C++17 | [**`subsim`**](https://github.com/RunTwice/subsim) (`run` · `replay` · `audit`) |

## Repositories

| Repository | Stack | Role | Latest Release | CI | Agent Spec |
| --- | --- | --- | --- | --- | --- |
| [**`RunTwice/runtwice`**](https://github.com/RunTwice/runtwice) | Python 3.10+ (stdlib only) | 3 flat commands: `map` (16-topic verification matrix & playbooks), `patches` (cross-language semantic fault sandbox), `audit` (anti-false-green DST receipt & replay gate) | [![Release](https://img.shields.io/github/v/release/RunTwice/runtwice)](https://github.com/RunTwice/runtwice/releases) | [![CI](https://github.com/RunTwice/runtwice/actions/workflows/ci.yml/badge.svg)](https://github.com/RunTwice/runtwice/actions/workflows/ci.yml) | [`llms.txt`](https://github.com/RunTwice/runtwice/blob/main/llms.txt) |
| [**`RunTwice/racepin`**](https://github.com/RunTwice/racepin) | Rust (Linux x86_64) | Unprivileged, zero-recompile thread race window amplifier & two-point rendezvous barrier (`ptrace` + `DR0–DR3` hardware breakpoints) | [![Release](https://img.shields.io/github/v/release/RunTwice/racepin)](https://github.com/RunTwice/racepin/releases) | [![CI](https://github.com/RunTwice/racepin/actions/workflows/ci.yml/badge.svg)](https://github.com/RunTwice/racepin/actions/workflows/ci.yml) | [`llms.txt`](https://github.com/RunTwice/racepin/blob/main/llms.txt) |
| [**`RunTwice/subsim`**](https://github.com/RunTwice/subsim) | C++17 Header-Only + Python CLI | Clean-room submodule Deterministic Simulation Testing (DST) kernel, 3-mode crash `SimDisk`, `SimNet` partitions, shrinker, `-MMD` anti-shadowing auditor | [![Release](https://img.shields.io/github/v/release/RunTwice/subsim)](https://github.com/RunTwice/subsim/releases) | [![CI](https://github.com/RunTwice/subsim/actions/workflows/ci.yml/badge.svg)](https://github.com/RunTwice/subsim/actions/workflows/ci.yml) | [`llms.txt`](https://github.com/RunTwice/subsim/blob/main/llms.txt) |

### A retry that should never happen

You cancel a scheduled task. The dashboard says "Cancelled." Looks good, right? The scheduler may have queued a second attempt. If the task already sent an invoice, the customer could get a duplicate.

Instead of waiting a minute to see what happens, control the timing, keep the real code in the loop, compare against an independent expectation, and run the smallest failing case against both `before` and `after`.

### How we work

- **Open-source first.** Compose mature judges (`z3-solver`, `Quint`, `Hypothesis`, `go test -fuzz`, `testing/synctest`, `Frontrun`, `loom`, `hyperfine`, `buf`). Build standalone engines only where real verification gaps exist.
- **Keep the real code in the loop.** Reject header shadowing, unused SUTs, and unhit breakpoints—a green run with zero exercised faults is rejected, not passed.
- **Built for humans and coding agents.** Every repository ships a compact `SKILL.md` and a high-signal `llms.txt`.
- **Predictable maintenance.** Independent SemVer per repo, strict anti-false-green CI gates, and documented limitations — see [`MAINTAINERS.md`](https://github.com/RunTwice/.github/blob/main/MAINTAINERS.md).

## Quick Start

```sh
# 1. Browse the 16-topic verification matrix (entry -> core -> systems) and spot missing paradigms
uv tool install git+https://github.com/RunTwice/runtwice
runtwice map && runtwice patches faults.json --root . --test-cmd '<your-test-cmd>' --json && runtwice audit receipt.json --require-faults --json

# 2. Reproduce a C++/Rust thread race without recompiling (Linux x86_64)
racepin barrier --point-a before_deduct --point-b concurrent_withdraw --release-order b-first --gap-ms 25 --json -- ./bank_race

# 3. Catch a C++17 WAL torn-write bug and verify the fix across 500 seeds + ASan/UBSan
uv tool install git+https://github.com/RunTwice/subsim
subsim run --work .subsim --driver examples/wal_kv/driver.cpp --sut examples/wal_kv/after --asan --require-faults -- --seeds 500
```

### What's hard to reproduce in your project?

[Share a public example](https://github.com/RunTwice/.github/issues/new). Tell us what you expected, what happened, and where you spent the most time waiting.
