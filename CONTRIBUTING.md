# Contributing to lexcodex

lexcodex is a knowledge graph of public regulatory information. Contributions take the form of pull requests that add, update, or supersede claims about crypto-asset regulation. Every claim must cite a primary source published by a regulator, legislator, or court.

## Ground rules

1. **Public sources only.** Regulator sites (FINMA, ESMA, SEC, MAS, SFC, ...), official journals (admin.ch, EUR-Lex, federalregister.gov), court registries (CourtListener, judiciary.hk), and central bank publications. Do **not** cite Westlaw, vLex, or any paywalled aggregator.
2. **Snapshot every source.** Save the original document (PDF or HTML) to the snapshots bucket, record its sha256 hash and retrieval timestamp in the relevant `sources/*.ttl` file, and link from the claim. Sources die; snapshots do not.
3. **Pinpoint cite.** Article, paragraph, page, or section. "FINMA Guidelines" is not a citation. "FINMA ICO Guidelines, 16 February 2018, §3.2.2" is.
4. **Date everything.** Every classification carries `lex:validFrom` and optionally `lex:validTo`. If a regulation supersedes another, link them with `lex:supersedes`.
5. **Never mutate.** Claims that turn out to be wrong are marked `lex:withdrawnBy` pointing to a corrected claim. The original stays in git history.
6. **One concept per PR.** New token? One PR. New regulation? One PR. New enforcement action? One PR. Easier to review, easier to revert.

## What you can contribute

| Contribution | Where it goes |
|--------------|---------------|
| Add a token to the registry | `tokens/<symbol>.ttl` |
| Classify a token in a jurisdiction | `jurisdictions/<j>/classifications/<token>.ttl` |
| Add a legal instrument | `jurisdictions/<j>/instruments/<slug>.ttl` |
| Record an enforcement action | `jurisdictions/<j>/enforcement/<slug>.ttl` |
| Add a source manifest | `jurisdictions/<j>/sources/<slug>.ttl` |
| Extend the ontology | `ontology/*.ttl` (requires discussion in an issue first) |

## PR checklist

- [ ] Files validate against SHACL shapes (`make validate` or run the workflow locally).
- [ ] Every new claim cites a primary source via `prov:wasDerivedFrom`.
- [ ] Source manifest exists in `sources/` with URL, retrieval timestamp, and sha256.
- [ ] `lex:validFrom` set on every time-bound claim.
- [ ] If superseding a prior claim, `lex:supersedes` is linked.
- [ ] Disclaimer footer untouched.

## Reviewer checklist

- [ ] Source URL resolves to the cited document or an archived copy.
- [ ] Snapshot hash matches the linked file.
- [ ] Citation is pinpoint, not generic.
- [ ] Classification reasoning is consistent with the cited test (Howey, FINMA functional test, MiCA Title definitions, etc.).
- [ ] No conflict with existing claims unless explicitly superseding.

## Code

Pipeline code lives in `ingest/`. Style: ruff, mypy strict, pytest. Site code lives in `site/`. Style: prettier, eslint, vitest. Run `make ci` before pushing.
