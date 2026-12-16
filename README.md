# graph-mermaid-export

Programmatic typed-graph builder exporting flowcharts, state diagrams, and Graphviz DOT from one model. Written in Python for graph algorithms, solvers, and knowledge graphs, it runs locally and its test suite is fully testable offline.

## Problem

Docs need diagrams that stay in sync with code. This builder holds nodes/edges/shapes once and renders Mermaid or DOT wherever needed.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Export the demo graph as Mermaid:

```bash
graph-mermaid-export --json
```

3. As Graphviz DOT:

```bash
graph-mermaid-export --format dot
```

## Architecture

Node ids sanitize to safe identifiers while quoted labels preserve display text. Shapes map between Mermaid brackets and DOT shape names; dashed styles and edge labels carry across formats.

## Usage

```python
from graph_mermaid_export import GraphBuilder

builder = GraphBuilder()
builder.add_edge("a", "b", label="goes")
print(builder.to_mermaid())
```

CLI flags: optional positional `graph`, `--format {mermaid,dot,state}`, `--direction`, and `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
