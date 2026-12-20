## Choose the Right Owner

- Put always-on safety constraints and core workflow decisions in `SKILL.md`.
- Put conditional procedures, rubrics, and detailed examples in one directly linked file under `references/`.
- Update `agents/openai.yaml` only for triggering, interface text, or dependency corrections.
- Report Reviewable protocol or MCP capability defects to their owning project instead of encoding brittle SAGE workarounds.
- Leave repository-specific conventions in that repository's instructions.

Prefer clarifying or removing guidance over adding another overlapping rule. Keep one coherent improvement theme per pull request.

## Promote an Improvement

When the user has explicitly authorized SAGE maintenance:

1. Use `earlAchromatic/sage` as the canonical source. Never treat the installed skill directory as the editable source of truth.
2. Start from the latest `origin/main` in a separate branch or worktree. Never add the improvement to the branch being reviewed.
3. Implement the smallest eligible change and keep detailed material in a reference rather than bloating `SKILL.md`.
4. Keep `agents/openai.yaml` aligned with the skill and preserve required MCP dependencies.
5. Run the official skill validator and `git diff --check`.
6. Forward-test behaviorally risky or substantial guidance changes when practical, using raw review artifacts without leaking the expected result.
7. Commit and open a separate pull request that states the observed gap, why it generalizes, and how the change was validated.

When maintenance is not authorized, do not mutate or publish. Report the candidate using this compact form:

```text
SAGE debrief: improvement candidate
Observed gap: ...
Evidence: ...
General lesson: ...
Smallest change: ...
Correct owner: ...
```

A review alone authorizes only the debrief. The default prompt's explicit maintenance instruction counts as authorization. Otherwise ask before making or publishing any change. Never edit the installed copy or mix an improvement into the reviewed branch.
