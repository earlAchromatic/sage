# SAGE activation checks

The entrypoint shrank from 4,334 to 938 tokens. With o200k_base and each applicable Markdown file counted once, a standard full code review went from 7,312 to 5,728 tokens. A frontend review with reproduction went from 7,893 to 6,772. These are guidance budgets. They exclude the PR, tool definitions, repeated reads and chat history.

## OpenHands

Run `python -m unittest discover -s tests` with the OpenHands SDK installed. The tests cover positive and negative keyword matches, one-time injection, the ACP catalog and the installed reference links. They require no credentials or model calls.

OpenHands 1.73.1 exports only the entrypoint to its ACP catalog. Keep the complete installed skill directory accessible across turns. The source uses the native OpenHands `triggers` extension. A generic skill validator can reject that field.

## Model-backed checks

The original and refactored skills ran through the installed SAGE launcher with Codex ACP 2.8.0 and GPT-6.3 Astra at high effort. Disposable conversations used synthetic Git repositories and a read-only MCP fixture. The harness observed prompt injection, reference reads, fixture calls and final answers. Publication and failure decisions were simulated. No Reviewable writes were made.

| Exercise | Observed behavior |
|---|---|
| `use sage`, then a debrief | Loaded no guides on activation. The follow-up read only the debrief guide without a second keyword injection. |
| Full review | Both versions found that an author-only mark could satisfy independent review. The refactor also caught it across a three-turn review. It proposed a blocking thread on the changed line and withheld approval. |
| Incremental review | Scanned both marked-to-head and base-to-head comparisons for renames before filtering paths. Retained both paths of the renamed file. |
| Single discussion and inherited drafts | Replied in the existing thread in chat. A separate audit found both inherited drafts and a pending mark visible only in the unfiltered file list. |
| Browser reproduction | Chromium showed a 540-pixel page growing to 973 pixels after a flex sizing change. Both revisions fit at 1280 pixels. |
| Identity and role routing | A mismatched user key stopped the review before PR data. Author work went to HELM and queue work went to sage-queue. |

Reference selection remains model-driven. One repeated full review also loaded the 463-token frontend guide. The ACP client sometimes reread the catalog entrypoint after injection. Neither full review loaded a worked example. Explicit requests loaded just the requested example. Earlier local Qwen trials caught the blocker but missed required scope or draft checks.

The literal phrase “use sage” can also appear in cooking or queue requests. The entrypoint routes these without loading review guides or using review tools.
