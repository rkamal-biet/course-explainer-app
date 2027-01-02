---
description: Implement a UI user story end to end - design, code, then test in the browser
argument-hint: <user story details>
---

Implement this UI user story in this project:

<user_story>
$ARGUMENTS
</user_story>

If the user story above is empty, ask the user for it and stop.

Run the three phases below in order. Wait for each phase to finish before starting the next, and do not skip any.

## Phase 1: Design

Invoke the `ux-design-planner` subagent with the full user story, word for word, plus any relevant details from this conversation.

Wait for its design, which ends with "Ready for coding". Show the user a short summary of the design and its assumptions, then continue without waiting for approval. Stop and ask only if the design depends on a decision that would significantly change what gets built.

## Phase 2: Coding

Implement the design yourself in this session; do not delegate it to a subagent.

1. Work through every item in the design's checklist, following `CLAUDE.md` and the existing code style. Stay within the scope of the story: do not build ideas the design marks as optional.
2. Add unit tests for the change.
3. Run all tests from the repository root with the virtualenv's Python: `python -m unittest discover -s tests`. Fix any failures before moving on.

## Phase 3: UI testing

Invoke the `ui-testing-agent` subagent. It cannot see this conversation, so give it:

- the user story
- what changed, and the files and page URLs affected
- the interaction flow from the design, with the expected result of each step

This is the Playwright verification that `CLAUDE.md` requires, so do not repeat it yourself.

Then act on its result:

- **PASS:** go to the final report.
- **FAIL:** fix the problem, rerun the unit tests, and invoke `ui-testing-agent` again. After 3 failed UI test runs in total, stop and report what is still broken.
- **BLOCKED:** report the reason. Do not claim the feature was verified.

## Final report

Tell the user:

- what was built, and the files changed
- the unit test results
- the UI test result and the screenshot path
- any checklist items not completed, and any optional ideas from the design

Do not commit or push unless the user asks.
