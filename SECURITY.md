# Security Policy

## Reporting a Vulnerability

Please report security issues privately through GitHub Security Advisories on the affected repository rather than opening a public issue:

- `https://github.com/RunTwice/runtwice/security/advisories/new`
- `https://github.com/RunTwice/racepin/security/advisories/new`
- `https://github.com/RunTwice/subsim/security/advisories/new`

## Scope & Trust Boundaries

- **`racepin`** uses Linux `ptrace(PTRACE_SEIZE)` and `DR0–DR3` hardware debug registers strictly for debugging/testing authorized binaries you own or spawn. Standard Linux `yama.ptrace_scope=1` protections are respected and never bypassed.
- **`subsim`** invokes your local C++ compiler (`g++` or `--cxx`) on the driver and `--sut`/`--shims` sources you explicitly provide.
- **`runtwice`** runs test commands you explicitly pass (e.g., `--test-cmd`) inside isolated temp/hardlink sandboxes. Do not run untrusted test suites on sensitive hosts.
