<!-- Thanks for contributing to lexcodex. -->

## What does this PR add or change?

<!-- One sentence. -->

## Type of contribution

- [ ] New token in registry
- [ ] New classification (token in jurisdiction)
- [ ] New legal instrument
- [ ] New enforcement action / case
- [ ] New / updated source manifest
- [ ] Ontology change (linked issue required)
- [ ] Code change (ingest / site / api)
- [ ] Docs

## Citations

<!-- Pinpoint cite for every claim. e.g. "FINMA ICO Guidelines, 16 Feb 2018, §3.2.2" -->

## Source verification

- [ ] Source URL is a primary publication (regulator, legislator, court)
- [ ] Source manifest exists in `jurisdictions/<j>/sources/` with URL, retrievedAt, sha256
- [ ] Snapshot uploaded to bucket / LFS
- [ ] Pinpoint citation included on every claim

## Time scoping

- [ ] `lex:validFrom` set on every time-bound claim
- [ ] If superseding prior claim, `lex:supersedes` linked
- [ ] If withdrawing prior claim, `lex:withdrawnBy` set on the original

## Checks

- [ ] `make validate` passes locally
- [ ] No paywalled sources cited
- [ ] No legal advice phrasing introduced
