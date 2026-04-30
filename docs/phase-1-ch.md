# Phase 1 — Switzerland (CH)

Switzerland is the first jurisdiction because:
- FINMA's classification framework is the cleanest in the world (3 categories + hybrid).
- Sources are entirely free and machine-accessible (admin.ch, finma.ch).
- Volume is tractable — a single contributor can reach reasonable coverage in 3–4 weeks.

## Goals

- Ship `v0.1-ch` release containing:
  - All FINMA published guidelines on crypto-assets.
  - Core federal statutes governing financial markets and DLT.
  - ~50 classified tokens with FINMA-aligned outcomes.
  - Obligations matrix linking each AssetClass to triggered duties under CH law.
  - Notable enforcement actions and Federal Administrative Court rulings.

## Source list

### Statutes (admin.ch consolidated text)

| Slug | Instrument | URL | Notes |
|------|------------|-----|-------|
| finsa | Financial Services Act (FinSA / FIDLEG) | admin.ch/SR 950.1 | conduct, prospectus, KIID |
| finia | Financial Institutions Act (FinIA / FINIG) | admin.ch/SR 954.1 | licensing of asset managers, securities firms |
| amla  | Anti-Money Laundering Act (AMLA / GwG) | admin.ch/SR 955.0 | KYC, beneficial owner, FINMA-supervised intermediaries |
| dlt-act | Federal Act on the Adaptation of Federal Law to Developments in DLT | admin.ch | omnibus 2021, ledger-based securities, DLT trading facility |
| nbg   | National Bank Act (NBG) | admin.ch/SR 951.11 | payment systems oversight, CBDC scope |
| banking-act | Banking Act (BankA / BankG) | admin.ch/SR 952.0 | deposit-taking, bank licence |

### FINMA guidance (finma.ch)

| Slug | Instrument | Date | Notes |
|------|------------|------|-------|
| finma-ico-2018 | ICO Guidelines | 2018-02-16 | foundational 3-category framework |
| finma-stablecoin-2019 | Supplement on stablecoins | 2019-09-11 | applies framework to peg models |
| finma-aml-circular | Circular 2016/7 Video and Online Identification | rolling | KYC for crypto onboarding |
| finma-circular-trading | Circular 2018/3 Outsourcing | applicability to crypto custodians |
| finma-staking-2023 | Guidance on staking | 2023-12-20 | bankruptcy treatment of staked assets |

### Court rulings

- Bundesverwaltungsgericht (Federal Administrative Court) decisions on FINMA enforcement involving token issuers — pull from `bvger.ch`.
- Swiss Federal Supreme Court (`bger.ch`) decisions where they exist on crypto matters.

## Token shortlist (initial 50)

Mix of:
- Top-cap payment tokens (BTC, LTC, BCH, XMR, ETH).
- Smart-contract platforms (ETH, SOL, AVAX, ADA, DOT, ATOM, NEAR, SUI, APT).
- Fiat-backed stablecoins (USDC, USDT, EURC, PYUSD, FDUSD).
- CH-issued / CH-relevant tokens (CHF stablecoins from Sygnum, AMINA; tokenized deposits; SDX securities).
- Asset-backed (PAXG, XAUT).
- Algorithmic / mixed (DAI, FRAX, USDe).
- Governance / DeFi (UNI, AAVE, MKR, COMP).
- Major NFT collections (BAYC, CryptoPunks) for NFT carve-out scope.
- Notable LSTs (stETH, rETH).

## CH AssetClass mapping

FINMA's three statutory categories, mapped to lexcodex taxonomy:

| FINMA category | Subclasses | lexcodex link |
|----------------|------------|---------------|
| Payment token (Zahlungs-Token) | — | `lex:PaymentToken` |
| Utility token (Nutzungs-Token) | — | `lex:UtilityToken` |
| Asset token (Anlage-Token) | equity, debt, fund, derivative | `lex:SecurityToken` and subclasses |
| Hybrid | combinations of above | `lex:HybridToken` (multi-class) |
| Stablecoin sub-treatment | by reference | added on top of above three based on functional test |

CH-specific subclass IRIs live in `jurisdictions/ch/instruments/finma-ico-2018.ttl` and link via `skos:closeMatch` to the neutral classes.

## Obligation map (CH)

| AssetClass (CH) | Trigger source | Obligation |
|-----------------|----------------|-----------|
| Payment token | AMLA Art. 2 §3 | AML supervision (FINMA-affiliated SRO, KYC) |
| Asset token (equity/debt-like) | FinSA Art. 35; CO 1156 | prospectus, key-information document |
| Asset token (collective investment) | CISA | licence as collective investment vehicle |
| Stablecoin (deposit-like) | Banking Act Art. 1 | possible bank licence; otherwise FinTech licence |
| Stablecoin (collective investment-like) | CISA | CISA licence |
| Custody of any token | Banking / FinIA | custody licence; bankruptcy segregation per DLT Act |
| Trading platform | DLT Act / Financial Market Infrastructure Act | DLT trading facility licence |

## Ingest pipeline (per source)

1. **Crawl** — fetch source URL with `requests`, follow content-type to PDF or HTML parse.
2. **Snapshot** — write blob to R2 (or LFS) keyed by sha256, write manifest TTL to `jurisdictions/ch/sources/<slug>.ttl`.
3. **Extract** — Claude (`claude-opus-4-7`, 1M context) with this contract:
   - Input: full source text + ontology TTL + few-shot examples of well-formed `ClassificationOutcome` and `LegalInstrument` triples.
   - Output: candidate TTL fragment + per-claim source pinpoint + confidence flag (`llm-draft`).
   - Use prompt caching: ontology + examples are static, so they go in the cache prefix; only the source text changes per call.
4. **Review** — open PR with the draft TTL; reviewer (initially solo) edits, sets `confidence` to `reviewed` or `verified`, and merges.
5. **Validate** — SHACL via CI before merge.
6. **Build** — main-branch push triggers artifact rebuild (`lexcodex.ttl`, `lexcodex.jsonld`, eventually SQLite).

## Extraction prompt skeleton

System prompt (cached):
- Role: "You are a legal analyst extracting structured triples for lexcodex."
- Embed `ontology/core.ttl` + `ontology/token-taxonomy.ttl` + `ontology/shapes.ttl`.
- Provide two or three worked examples of source-text → TTL.
- Hard rules: "Every claim must include `prov:wasDerivedFrom` pointing to the source IRI provided. Every claim must declare `lex:validFrom`. Cite pinpoints down to article/section/paragraph. Set `lex:confidence \"llm-draft\"`. Do not invent facts."

User prompt (per source):
- The source IRI + retrieved text.
- Specific extraction target ("classifications + obligations only", "enforcement action only", etc.).

## Milestones

| Week | Deliverable |
|------|-------------|
| 1 | Source crawler + snapshot manifest writer; FINMA ICO 2018 + stablecoin supplement ingested as source manifests + LegalInstrument nodes. |
| 2 | All 6 statutes + 5 FINMA guidance docs as instruments; obligation map TTL complete. |
| 3 | First 25 tokens classified; review loop tested end-to-end; SHACL passing on every PR. |
| 4 | Remaining 25 tokens; first batch of court rulings + enforcement actions; `v0.1-ch` release tagged. |

## Risks & mitigations

- **PDF extraction noise** — FINMA PDFs are clean, but DLT Act omnibus is huge. Mitigation: chunk by article and feed through prompt cache.
- **Multi-language drift** — admin.ch publishes DE/FR/IT/EN. Use EN where authoritative; otherwise DE and record `lex:language`.
- **Hybrid tokens** — many real tokens are hybrids. Encode as multiple `ClassificationOutcome` nodes pointing to multiple `lex:AssetClass`, plus one to `lex:HybridToken`.
- **Reviewer fatigue (solo)** — favor coarse classifications first (top-50 most-discussed tokens), then deepen. Quality > coverage in v0.1.

## Out of scope for Phase 1

- Cantonal-level rules (CH is federal-only for crypto).
- Tax law (separate effort, would warrant its own KG branch).
- Prudential capital details for full-bank licensees.
- Real-time crawling — daily diff is sufficient.
