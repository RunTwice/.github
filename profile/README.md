![RunTwice — Once to reproduce. Twice to verify.](https://raw.githubusercontent.com/RunTwice/.github/main/profile/banner.svg)

We’re building open-source tools that help developers and coding agents turn hard-to-reproduce bugs into small, repeatable experiments.

### A retry that should never happen

You cancel a scheduled task. The dashboard says “Cancelled.” Looks good, right?

The scheduler may have queued a second attempt. If the task already sent an invoice, the customer could get a duplicate.

Instead of waiting a minute to see what happens, feed the cancellation event to the real scheduler and inspect the retry queue. Run the same experiment against the fix. Check that the cancellation was processed, no retry was queued, and a temporary failure still gets a retry when it should.

### How we work

- **Control the timing.** Put events in the order that triggers the bug. Advance a test clock when waiting adds no evidence.
- **Keep the real code in the loop.** Isolate the component and compare its behavior with an independent expectation.
- **Verify the fix.** Replay the smallest failing case on both versions and confirm the outcome through the user-facing path.

### What's hard to reproduce in your project?

[Share a public example](https://github.com/RunTwice/.github/issues/new). Tell us what you expected, what happened, and where you spent the most time waiting.
