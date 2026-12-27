# Contributing to RunTwice

You can contribute a missed bug, a reproducible test, a documentation fix or a change to a tool. See [the maintenance policy](MAINTAINERS.md) for scope, triage and release practices.

## Share a bug that passing tests missed

[Submit a verification case](https://github.com/RunTwice/.github/issues/new?template=verification_case.yml) with a small public example. You can start without a fix. If a RunTwice tool itself gave the wrong result, use the affected repository's bug report form. Report security issues [privately](SECURITY.md).

1. **State the rule and the input.** In the [discount example](https://github.com/RunTwice/runtwice/blob/main/examples/01-catch-a-real-bug/README.md), an order of exactly 100 should cost 90.
2. **Explain the origin.** For a real fix, identify the broken and fixed revisions when available. For a deliberate mutation, show the edit and the behavior it models. An invented example can illustrate a risk without implying a production incident.
3. **Compare the checks.** The original suite tested 50 and 200. Both still passed after the mutation. The stronger suite tested 100 and caught the error. Mark a proposed check as untested if you have not run it.
4. **Make it repeatable.** Include the commands, relevant environment, expected and observed results, and any remaining uncertainty. A short failing assertion is often enough.

Only share material you have permission to publish. Include source and reuse terms for contributed code or data. Remove secrets, personal details, private paths and proprietary content. You can use synthetic data or link to a public example.

## Principles

1. **Use existing tools first.** Prefer mature open-source tools to new wrappers that require ongoing maintenance.
2. **Keep implementations independent and small.** Follow clean-room practices. The `runtwice` and `subsim` CLIs have no third-party runtime dependencies. The `subsim` C++17 kernel is header-only.
3. **Test both outcomes.** Every new check, fault injector or tracer feature needs a positive test that detects the target behavior and a negative test that rejects a run where the check never fired.
4. **Verify what ships.** Test built Python wheels and source distributions outside the checkout. Verify binary releases against real examples before publishing.

## AI-assisted contributions

The person submitting the change is responsible for reviewing the diff and verifying its behavior. Check the actual output before claiming success. Distinguish what you ran from what an agent suggested and list any checks you could not perform. An agent's summary alone cannot establish that a fix works.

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

- Fill in the [PR template](.github/PULL_REQUEST_TEMPLATE.md). Include the commands you ran, the results you observed and any gaps.
- Ensure the `ci-gate` check passes on every targeted platform/runtime.
- Update `llms.txt` and `README.md` if CLI flags, limitations, or JSON receipt schemas change.
- Never commit secrets, personal paths, or proprietary code.
