Read `principles.md` from the local `earlAchromatic/judgement` checkout before assessing code. Use `~/.agents/judgement` or, only if that directory is absent, `~/.openhands/judgement`. For visible interaction, layout or rendering also read `frontend.md` there. Use one checkout throughout. If a required page is missing, report the path and stop affected work. Do not auto-install or update the library.

Read applicable AGENTS.md and relevant README or linked product sections for each repository in scope. Check the target revision for the conventions it relies on. Reconstruct the expected workflow independently of the proposed implementation.

For each affected Reviewable repository, read the root instructions and relevant README sections at the target revision. These links locate the files on the default branch.

- Reviewable client — [AGENTS.md](https://github.com/Reviewable/reviewable-client/blob/master/AGENTS.md) and [README.md](https://github.com/Reviewable/reviewable-client/blob/master/README.md)
- Reviewable server — [AGENTS.md](https://github.com/Reviewable/reviewable-server/blob/master/AGENTS.md) and [README.md](https://github.com/Reviewable/reviewable-server/blob/master/README.md)

## Review Workflow

1. Reconstruct the intent first.
   Read the PR title, changelog entry, author notes, linked issue, plans, and review discussion history. Decide whether the change is a bug fix, UI/product change, refactor, migration, infrastructure change, or mixed work. If a bug fix is buried inside refactoring, ask where the fix is exactly.
   For migrations, major compatibility removals, ownership handoffs, or changes that explicitly mirror or couple behavior across PRs, review every behavior-coupled companion PR through its own Reviewable file, discussion, and mark workflow before deciding the review is complete. Include its coupled changes in the review boundary; do not expand the boundary for merely related or context-only links.

2. Build the workflow model.
   Trace the user path before commenting: opening a review, navigating files, switching revisions, publishing drafts, changing sidebars or overlays, using hotkeys, toggling settings, reloading, going back/forward, loading with missing data, or recovering from errors.

3. Stress state and timing.
   Look for async races, cached `undefined`, watcher timing, created vs mounted timing, cleanup on unmount, delayed callbacks, debounced/throttled work, promises that may reject before handlers attach, route/hash changes, reconnects, local/server state sync, Firebase latency, and transient model states.

4. Probe real edge cases.
   Test a minimal valid input against both revisions. A demonstrated violation of a core contract is blocking. Require evidence before relying on a hypothetical caller safeguard.
   Check empty values, null/missing model branches, 0 files, commit-message-only revisions, teams vs users, bots/agents, signed-out/auth-stale states, inaccessible orgs/repos, offline/disconnected state, private/missing permissions, long file paths, many revisions, large reviews, and browser differences such as Safari, Firefox, Chrome, iOS, and device-emulated mobile.

5. Verify proportionately.
   Use browser testing when the change affects user-visible behavior, routing, lifecycle timing, async state, focus, hotkeys, scrolling, overlays, responsive layout, browser APIs, or another behavior static inspection cannot establish confidently. Before controlling a browser, read [browser-verification.md](browser-verification.md), define the workflow and expected result, and respect any user restriction on browser control. Never use production Reviewable as a feature test surface. Compare base and PR behavior when it clarifies a regression. Only claim tests personally performed and behavior actually observed; attribute evidence supplied by the user or another reviewer.

## Reviewable checks

- Trace the affected domain path through revisions, file matrix, discussions, publication, locators, onboarding, participants, verdicts or settings as appropriate. Challenge plausible bot comments against actual model semantics.
- Use the client instructions for model access, compilation, security rules, mounted state, timestamps and generated assets. Check the owning implementation when documentation is incomplete.
- When a change centralizes casing or another normalization boundary, map raw input to canonical key, preserved display value, and downstream consumers. Sweep the tracked source tree for related conversions, state the sweep scope, and classify every remaining conversion as redundant or required at a raw-data, datastore, queue, or public-service boundary before claiming the sweep is complete.
- For Reviewable MCP workflows, use Reviewable as the source of truth for discussion state and dispositions; GitHub review state is often only the Reviewable sync artifact.
