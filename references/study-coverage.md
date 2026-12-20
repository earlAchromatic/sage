# Historical top-level comment study

## Discovery and Coverage

Two global GitHub connector searches, with no repository restriction:

```text
is:pr reviewed-by:earlAchromatic -author:earlAchromatic
is:pr commenter:earlAchromatic -author:earlAchromatic
```

Used `sort=created`, `order=asc`, `topn=100`. Search each with `created:<2022-01-01`, the calendar year 2022, and years 2023–2026. Annual 2023–2026 results hit the cap, so replace them with nonoverlapping calendar quarters; the final interval is `2026-07-01..2026-09-03`. All 30 quarter queries returned below 100 (maximum 60). Together with the 12 initial date partitions, these are 42 logged queries. Pre-2022 returned zero; that does not prove there were no earlier reviews. Creation-date filtering is not publication-date filtering.

| PR creation period | Reviewed-by candidates | Commenter candidates |
| --- | ---: | ---: |
| Before 2022 | 0 | 0 |
| 2022 | 90 | 92 |
| 2023 | 117 | 122 |
| 2024 | 127 | 131 |
| 2025 | 183 | 184 |
| 2026 through September 3 | 118 | 119 |
| Total | 635 | 648 |

Deduplication by PR URL yielded 648 candidates across 20 repositories; all reviewed-by candidates were in the commenter set. These are candidates, not a count of human reviews. Extra bounded oldest/2024/latest-2025/latest-2026 searches provided initial sample seeds, not additional population counts.

The connector supplies no cursor, `total_count`, or `incomplete_results`. Below-cap partition results avoid known truncation but cannot establish index completeness. An independent `gh api --method GET search/issues -f q='<query>' -f sort=created -f order=asc -f per_page=100 --paginate --slurp` attempt hit GitHub's HTTP 403 secondary rate limit; retries stopped. No successful GitHub pagination-total check is claimed.

### Repository Inventory and Live Sampling

The production `sage-review` connection's live choose-review-provider and review-code protocols were read first. The research used identity lookup, discussion lists without filters, and resource reads only. For each successful sample, every listed discussion resource, including `-top`, was fetched. The API returned no continuation cursor. Main-top bodies were compared with contextual concern/reply histories and publication timestamps. Current participant dispositions were not treated as historical dispositions.

| Repository | Discovery candidates | PRs with live discussion resources fetched |
| --- | ---: | --- |
| Reviewable/reviewable-client | 497 | 345, 356, 514, 966, 968, 1015, 1726, 1737, 1743, 1816, 1893, 1894, 1908, 1940, 2024, 2042 |
| Reviewable/reviewable-server | 63 | 201, 520, 929 |
| Reviewable/Reviewable | 19 | 1185, 1253, 1313 |
| Reviewable/firetruss | 14 | 4, 41 |
| Reviewable/home | 13 | 3, 62 |
| Reviewable/firetruss-worker | 5 | 1 |
| Reviewable/reviewable-command | 2 | 27 |
| Reviewable/enterprise-tools | 1 | 7 |
| Reviewable/experiments | 1 | 11 |
| Reviewable/firecrypt | 1 | 24 |
| Reviewable/hubkit | 1 | 12 |
| Reviewable/reviewable-enterprise | 1 | 60 (comment identities only; no license/code inspection) |
| Reviewable/reviewable-settings | 1 | 1 |
| Reviewable/tribute | 1 | 17 |
| Reviewable/vue-element-spy | 1 | 7 |
| Riley0000/portfolio-website | 1 | 12 |
| Hyperion-Web/Nebula | 2 | Excluded test activity; GitHub #11 contains localhost exercises |
| oscl8tr-org/testing-reviewable | 22 | Test repository; not used for style conclusions |
| Reviewable/testing | 1 | Test repository; not used for style conclusions |
| oxalorg/sakura | 1 | GitHub #121 is casual acknowledgement; not a review round |

This produced 367 live resources across 37 PRs in 16 repositories. Exact-human bodies in that sample span May 16, 2022 through August 21, 2026. Two initial loading timeouts (docs #1185 and home #3) succeeded on one retry each. Companion GitHub inspection covered 26 selected timelines across 13 repositories; its normalization and absent page metadata prevent using it alone to prove a negative.

Selection deliberately included older/recent, small/large, client/non-client, approvals, questions, no-top cases, and agent controls. It combined chronological seeds, broad repository discovery, and recovered historical leads. It is a purposive sample, not random or exhaustive; no posting-frequency estimate follows from it.

### Existing Corpus Provenance

The June 17, 2026 task `Design code review style prompt` researched Reviewable/reviewable-client and produced the original reviewer skill. Its original `/tmp/reviewable-review-style` corpus no longer exists. The retained task transcript preserves query commands, selected outputs, eight complete PR submission records, and 48 distinct exact-human comments from individually fetched Reviewable resources.

That task used paginated repository-wide REST issue/inline comments and outer GraphQL `reviewed-by` search, but each PR's nested `reviews(first:100)` was not paginated. Its reported 591 PRs / 1,187 submissions included 132 Jacob-authored PRs and agent sync. Removing own PRs yielded 459 / 843, still not a clean human-top-comment population. Cleaning bundled review bodies also mixed locations. Those old aggregate counts were not used to infer summary frequency. The useful #1893, #1894, #1940, and #1816 leads were re-read live for this study.

Access is limited to the connected account, surviving published data, search indexing, and exposed APIs. Deleted or inaccessible material, other logins, and unrecorded communication are outside the evidence. Identity fields verify the recorded human account, not who physically typed every word. No exhaustive-history claim is warranted.

## Maintenance Decision

SAGE owns this gap: its handoff example repeated an inline finding as a top-level recap, while core comment selection had no default against that duplication. The focused fix is the core selection rule, neutral `comment` labels, a clear private-handoff distinction, and examples with an explicit empty top-level category. Publication safety, substantive review-level threads, final approval semantics, and the causal private narrative remain intact.
