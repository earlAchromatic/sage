# Reviewable access

Use only `mcp__sage_review__*` and the same sage-review connection for returned resources. Read `reviewable://skills/choose-review-provider` for provider selection and `reviewable://skills/query-review-items` for query syntax. Follow the live workflow for operations, subject to SAGE's identity and publication gates. Reviewable owns revisions, comparison bounds, scope, discussions, dispositions and draft state. GitHub review state may just reflect sync.

For code review, before reading PR state call `read_mcp_resource(server="sage-review", uri="reviewable://skills/review-code")` or the equivalent resource reader. If it fails, stop. Never invent URIs.

Then use the exposed sage-review tools (possibly grouped under `mcp__sage_review`). Get `review_state`, `review_revisions_list`, `review_files_list(query="+needs:me")` and unfiltered `review_discussions_list` with the same reference. Read relevant discussions. Before a snapshot also list `+draft` discussions and unfiltered files, following [publication](publication.md).

If a capability seems missing, inspect SAGE tools and resources first. Only for a genuine gap explain and narrowly use GitHub for supporting information. Never switch review channels, comment through GitHub, or use generic, author or replicant credentials. Stop if a different provider is required.

- If a wrong-identity write occurs, stop, report every affected draft key and body, keep it unpublished, and explain any manual cleanup required when the connection cannot delete drafts.
