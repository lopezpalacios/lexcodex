"""SHACL validation for lexcodex TTL files. Run via `make validate` and CI."""

from __future__ import annotations

import sys
from pathlib import Path

from pyshacl import validate
from rdflib import Graph

SHAPES_FILE = Path(__file__).resolve().parent.parent / "ontology" / "shapes.ttl"


def load_graph(paths: list[Path]) -> Graph:
    g = Graph()
    for p in paths:
        g.parse(p, format="turtle")
    return g


def main(argv: list[str]) -> int:
    if not argv:
        print("usage: validate.py <ttl-file> [<ttl-file> ...]", file=sys.stderr)
        return 2

    data_paths = [Path(a) for a in argv]
    missing = [p for p in data_paths if not p.exists()]
    if missing:
        for p in missing:
            print(f"missing: {p}", file=sys.stderr)
        return 2

    data = load_graph(data_paths)
    shapes = Graph().parse(SHAPES_FILE, format="turtle")

    conforms, _, report_text = validate(
        data_graph=data,
        shacl_graph=shapes,
        inference="rdfs",
        abort_on_first=False,
        meta_shacl=False,
        debug=False,
    )

    if not conforms:
        print(report_text)
        return 1

    print(f"OK — {len(data_paths)} file(s) conform to lexcodex shapes.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
