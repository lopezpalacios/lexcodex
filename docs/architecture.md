# Architecture

## Principles

1. **Data-as-code.** Every claim is a TTL file in git. PR review = legal review.
2. **Provenance over inference.** No claim without a primary source citation.
3. **Bitemporal.** Every claim carries valid-time (`validFrom`/`validTo`) and transaction-time (`recordedAt`).
4. **Multi-consumer.** Same data feeds humans (browser UI), LLMs (RAG), and SPARQL clients.
5. **No paywalls.** Public regulators only.

## Stack

| Layer | Tool | Why |
|-------|------|-----|
| Storage of truth | Turtle files in git | versioned, reviewable, diffable |
| Validation | SHACL (pyshacl) | schema enforcement on PR |
| Build | rdflib | merge to TTL + JSON-LD |
| Query mirror | SQLite + FTS5 + sqlite-vec (Phase 1+) | embeddable, distributable, RAG-friendly |
| Source archive | Cloudflare R2 (or LFS) | immutable blobs keyed by sha256 |
| UI | SvelteKit static + sql.js / sqlite-wasm | runs on GitHub Pages, queries SQLite in-browser |
| API | Cloudflare Worker (Phase 2) | optional public read API |
| Ingest | Python + Anthropic SDK | extraction with prompt caching |
| CI | GitHub Actions | validate, build, deploy |

## Data flow

```
Regulator publishes doc
       │
       ▼
   crawler → R2 snapshot (immutable, hashed)
       │
       ▼
  source manifest TTL  ─────►  PR
       │
       ▼
   extractor (Claude) → draft TTL claims
       │
       ▼
        PR review (human) → confidence flips llm-draft → reviewed/verified
       │
       ▼
      merge to main
       │
       ▼
   build/* artifacts (TTL, JSON-LD, SQLite)
       │
       ├─► GitHub Release
       ├─► GitHub Pages site
       └─► CF Worker reads SQLite from R2 → serves API
```

## Naming & IRIs

- Ontology: `https://lexcodex.org/ontology#`
- Tokens:    `https://lexcodex.org/token/<symbol-or-uuid>`
- Instruments: `https://lexcodex.org/<j>/instrument/<slug>`
- Sources:    `https://lexcodex.org/<j>/source/<slug>`
- Cases:      `https://lexcodex.org/<j>/case/<slug>`
- Classifications: blank-node-style or `…/classification/<uuid>` if cross-referenced

## Extension points

- Per-jurisdiction subclasses live in `jurisdictions/<j>/instruments/*.ttl`, linked via SKOS to neutral classes.
- New asset classes (e.g. some future "agentic token" category) extend `lex:CryptoAsset` in `ontology/token-taxonomy.ttl`.
- New obligation types extend `lex:Obligation` in `ontology/core.ttl`.

## Out of scope

- Tax classification (warrants a sibling KG, not part of this one).
- Prudential capital ratios in numerical detail (cite the rule, do not encode the formula).
- Real-time alerts beyond daily crawl diff.
