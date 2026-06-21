from collections.abc import Generator
from typing import NamedTuple

type NodeId = int
type EdgeId = int
type Graph[T] = dict[NodeId, list[GraphEdge[T]]]


class GraphEdge[T](NamedTuple):
    """Edge to a target node with a value."""

    id: EdgeId
    target: NodeId | None
    value: T


def traverse_edges_dfs[T](
    graph: Graph[T],
    *,
    source_node: NodeId,
    skip_even: bool = False,
    skip_odd: bool = False,
) -> Generator[GraphEdge[T]]:
    """Traverse the edges of the given graph with DFS."""
    visited = set()
    stack = [(source_node, 0, 0)]

    while stack:
        node, index, depth = stack.pop()
        edges = graph.get(node, [])

        if index >= len(edges):
            continue

        edge = edges[index]

        if edge.id in visited:
            continue
        visited.add(edge.id)

        stack.append((node, index + 1, depth))
        if edge.target is not None:
            stack.append((edge.target, 0, depth + 1))

        odd = bool(depth % 2)
        if not (skip_even and not odd) and not (skip_odd and odd):
            yield edge


def get_edge_path[T](
    graph: Graph[T], target_edge: GraphEdge[T], *, source_node: NodeId
) -> list[tuple[NodeId, EdgeId]]:
    """Return the path to the given edge via DFS."""
    path: list[tuple[NodeId, EdgeId]] = []
    visited = set()
    stack = [(source_node, 0)]

    while stack:
        node, index = stack.pop()
        edges = graph.get(node, [])

        if index >= len(edges):
            path.pop()
            continue

        if index > 0:
            path.pop()

        edge = edges[index]

        if edge.id in visited:
            continue
        visited.add(edge.id)

        path.append((node, edge.id))
        if edge.id == target_edge.id and edge.target == target_edge.target:
            return path

        stack.append((node, index + 1))
        if edge.target is not None:
            stack.append((edge.target, 0))

    error_message = f"Edge '{target_edge}' not found in graph"
    raise ValueError(error_message)
