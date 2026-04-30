"""Build lexcodex distribution artifacts:
  build/lexcodex.ttl   — merged RDF dump
  build/lexcodex.jsonld — flat JSON-LD per token
  build/lexcodex.db    — SQLite mirror (FTS5 + sqlite-vec, hooked up later)

Phase 0 implementation: TTL merge + JSON-LD only. SQLite path is a stub
that will land alongside the embeddings pipeline in Phase 1.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from rdflib import Graph


def gather_ttl(roots: list[Path]) -> list[Path]:
    out: list[Path] = []
    for root in roots:
        if root.is_file() and root.suffix == ".ttl":
            out.append(root)
        elif root.is_dir():
            out.extend(sorted(root.rglob("*.ttl")))
    return out


def merge(paths: list[Path]) -> Graph:
    g = Graph()
    for p in paths:
        g.parse(p, format="turtle")
    return g


def write_ttl(g: Graph, out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    g.serialize(destination=out, format="turtle")


def write_jsonld(g: Graph, out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    data = json.loads(g.serialize(format="json-ld"))
    with out.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def main() -> int:
    ap = argparse.ArgumentParser(description="Build lexcodex artifacts.")
    ap.add_argument("--ontology", type=Path, action="append", required=True)
    ap.add_argument("--data", type=Path, action="append", required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()

    sources = gather_ttl(args.ontology + args.data)
    if not sources:
        print("no .ttl files found")
        return 1

    g = merge(sources)
    write_ttl(g, args.out / "lexcodex.ttl")
    write_jsonld(g, args.out / "lexcodex.jsonld")

    print(f"merged {len(sources)} files, {len(g)} triples → {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
