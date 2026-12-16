from graph_mermaid_export import GraphBuilder, export_graph
from graph_mermaid_export.cli import main


def test_mermaid_and_dot_output():
    builder = GraphBuilder()
    builder.add_node("a", label="Alpha", shape="diamond")
    builder.add_edge("a", "b", label="goes")
    mermaid = builder.to_mermaid()
    assert mermaid.startswith("graph LR")
    assert '"Alpha"' in mermaid and "-->|goes|" in mermaid
    dot = builder.to_dot()
    assert dot.startswith("digraph G {")
    assert "shape=diamond" in dot


def test_export_formats_and_state():
    out = export_graph(["x", "y"], [["x", "y", "next"]], fmt="state")
    assert out.startswith("stateDiagram-v2")
    assert "x --> y: next" in out


def test_cli(capsys):
    assert main(["--format", "dot"]) == 0
    assert "digraph G" in capsys.readouterr().out
