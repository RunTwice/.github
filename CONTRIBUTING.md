# Contributing to RunTwice

Thank you for helping improve deterministic verification tooling!

## Principles

1. **OSS-first**: Prefer composing existing mature open-source tools over adding maintenance-heavy wrappers.
2. **Clean-room & minimal**: Keep dependencies tiny (zero third-party runtime deps in `runtwice` and `subsim` CLI; header-only C++17 kernel in `subsim`).
3. **Anti-false-green tests**: Every new check, fault injector, or tracer feature needs a test demonstrating both **positive detection** (fails/triggers when bug is present) and **negative rejection** (does not silently pass when unexercised).

## Running Tests Locally

- **`RunTwice/runtwice`**: `python3 -B -m unittest discover -s tests -v`
- **`RunTwice/racepin`** (Linux x86_64): `cargo test --verbose`
- **`RunTwice/subsim`**:
  ```sh
  g++ -std=c++17 -O1 -g -Wall -Wextra -Werror -fsanitize=address,undefined -fno-sanitize-recover=undefined -Iinclude tests/test_kernel.cpp -o /tmp/test_kernel_asan && /tmp/test_kernel_asan
  python3 -B -m unittest discover -s tests -v
  ```

## Pull Request Checklist

- Keep changes focused and well-scoped.
- Ensure CI passes on every targeted platform/runtime.
- Update `llms.txt` and `README.md` if CLI flags or JSON receipt schemas change.
- Never commit secrets, personal paths, or proprietary code.
