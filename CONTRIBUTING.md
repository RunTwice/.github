# Contributing to RunTwice

Thank you for helping improve deterministic verification tooling! See [`MAINTAINERS.md`](MAINTAINERS.md) for scope, triage, release, and anti-false-green policies.

## Principles

1. **OSS-first**: Prefer composing existing mature open-source tools over adding maintenance-heavy wrappers.
2. **Clean-room & minimal**: Keep dependencies tiny (zero third-party runtime deps in `runtwice` and `subsim` CLI; header-only C++17 kernel in `subsim`).
3. **Anti-false-green tests**: Every new check, fault injector, or tracer feature needs a test demonstrating both **positive detection** (fails/triggers when bug is present) and **negative rejection** (does not silently pass when unexercised).
4. **Verify what ships**: Python repositories must test built wheels and sdists outside the git checkout; binary releases must be verified against real examples before publishing.

## Running Checks Locally

- **`RunTwice/runtwice`**:
  ```sh
  ruff check runtwice tests
  python3 -B -m unittest discover -s tests -v
  ```
- **`RunTwice/racepin`** (Linux x86_64):
  ```sh
  cargo fmt --all -- --check
  cargo clippy --all-targets -- -D warnings
  cargo test --locked --verbose
  ```
- **`RunTwice/subsim`**:
  ```sh
  ruff check subsim tests
  g++ -std=c++17 -O2 -Wall -Wextra -Werror -Wpedantic -Iinclude tests/test_kernel.cpp -o /tmp/test_kernel && /tmp/test_kernel
  g++ -std=c++17 -O1 -g -Wall -Wextra -Werror -Wpedantic -fsanitize=address,undefined -fno-sanitize-recover=undefined -Iinclude tests/test_kernel.cpp -o /tmp/test_kernel_asan && /tmp/test_kernel_asan
  python3 -B -m unittest discover -s tests -v
  ```

## Pull Request Checklist

- Fill in the PR template (`Problem`, `Change`, `Verification`, `Compatibility impact`).
- Ensure the `ci-gate` check passes on every targeted platform/runtime.
- Update `llms.txt` and `README.md` if CLI flags, limitations, or JSON receipt schemas change.
- Never commit secrets, personal paths, or proprietary code.
