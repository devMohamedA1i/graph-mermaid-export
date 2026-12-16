"""CLI for graph-mermaid-export."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from . import __version__
from .core import export_graph


def build_parser():
    p = argparse.ArgumentParser(
        prog="graph-mermaid-export", description="Export graphs to Mermaid/DOT."
    )
    p.add_argument("graph", nargs="?", type=Path, default=None)
    p.add_argument("--format", choices=["mermaid", "dot", "state"], default="mermaid")
    p.add_argument("--direction", default="LR")
    p.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


DEMO_NODES = [
    {"id": "start", "label": "Start", "shape": "stadium"},
    {"id": "check", "label": "Valid?", "shape": "diamond"},
    {"id": "end", "label": "End", "shape": "stadium"},
]
DEMO_EDGES = [["start", "check"], ["check", "end", "yes"], ["check", "start", "no"]]


def main(argv=None):
    args = build_parser().parse_args(argv)
    try:
        if args.graph:
            data = json.loads(args.graph.read_text(encoding="utf-8"))
            nodes, edges = data.get("nodes", []), data.get("edges", [])
        else:
            nodes, edges = DEMO_NODES, DEMO_EDGES
        text = export_graph(nodes, edges, fmt=args.format, direction=args.direction)
        print(json.dumps({"output": text}, indent=2) if args.json else text)
        return 0
    except Exception as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
