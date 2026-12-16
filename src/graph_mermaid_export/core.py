"""Typed graph builder exporting Mermaid and Graphviz DOT."""

from __future__ import annotations


def _safe_id(node):
    text = str(node)
    out = []
    for ch in text:
        out.append(ch if ch.isalnum() or ch == "_" else "_")
    cleaned = "".join(out).strip("_") or "node"
    if cleaned[0].isdigit():
        cleaned = "n_" + cleaned
    return cleaned


class GraphBuilder:
    def __init__(self, directed=True):
        self.directed = bool(directed)
        self.nodes = {}
        self.edges = []

    def add_node(self, node_id, label=None, shape="rect"):
        key = str(node_id)
        self.nodes[key] = {
            "label": str(label if label is not None else node_id),
            "shape": str(shape),
        }
        return key

    def add_edge(self, source, target, label=None, style="solid"):
        if str(source) not in self.nodes:
            self.add_node(source)
        if str(target) not in self.nodes:
            self.add_node(target)
        self.edges.append(
            {
                "source": str(source),
                "target": str(target),
                "label": str(label) if label is not None else None,
                "style": str(style),
            }
        )
        return len(self.edges) - 1

    def to_mermaid(self, direction="LR"):
        lines = [("graph TD" if direction == "TD" else f"graph {direction}")]
        shapes = {
            "rect": ("[", "]"),
            "rounded": ("(", ")"),
            "stadium": ("([", "])"),
            "diamond": ("{", "}"),
            "circle": (")((", ")))"),
        }
        for node_id, meta in self.nodes.items():
            open_shape, close_shape = shapes.get(meta["shape"], ("[", "]"))
            lines.append(f'    {_safe_id(node_id)}{open_shape}"{meta["label"]}"{close_shape}')
        arrow = "-->" if self.directed else "---"
        dashed = "-.->" if self.directed else "-.-"
        for edge in self.edges:
            current = dashed if edge["style"] == "dashed" else arrow
            label = f"|{edge['label']}|" if edge["label"] else ""
            lines.append(
                f"    {_safe_id(edge['source'])} {current}{label} {_safe_id(edge['target'])}"
            )
        return "\n".join(lines)

    def to_state_diagram(self):
        lines = ["stateDiagram-v2"]
        for node_id, meta in self.nodes.items():
            lines.append(f"    state {meta['label']} as {_safe_id(node_id)}")
        for edge in self.edges:
            label = f": {edge['label']}" if edge["label"] else ""
            lines.append(f"    {_safe_id(edge['source'])} --> {_safe_id(edge['target'])}{label}")
        return "\n".join(lines)

    def to_dot(self):
        lines = ["digraph G {" if self.directed else "graph G {"]
        for node_id, meta in self.nodes.items():
            shape_map = {
                "rect": "box",
                "rounded": "box",
                "diamond": "diamond",
                "circle": "circle",
                "stadium": "box",
            }
            shape = shape_map.get(meta["shape"], "box")
            lines.append(f'    {_safe_id(node_id)} [label="{meta["label"]}", shape={shape}];')
        connector = "->" if self.directed else "--"
        for edge in self.edges:
            attrs = []
            if edge["label"]:
                attrs.append(f'label="{edge["label"]}"')
            if edge["style"] == "dashed":
                attrs.append("style=dashed")
            suffix = f" [{', '.join(attrs)}]" if attrs else ""
            lines.append(
                f"    {_safe_id(edge['source'])} {connector} {_safe_id(edge['target'])}{suffix};"
            )
        lines.append("}")
        return "\n".join(lines)


def export_graph(nodes, edges, fmt="mermaid", direction="LR"):
    builder = GraphBuilder(directed=True)
    for node in nodes or []:
        if isinstance(node, dict):
            builder.add_node(node.get("id"), node.get("label"), node.get("shape", "rect"))
        else:
            builder.add_node(node)
    for edge in edges or []:
        label = edge[2] if len(edge) > 2 else None
        builder.add_edge(edge[0], edge[1], label=label)
    if fmt == "mermaid":
        return builder.to_mermaid(direction=direction)
    if fmt == "dot":
        return builder.to_dot()
    if fmt == "state":
        return builder.to_state_diagram()
    raise ValueError(f"unknown export format: {fmt}")
