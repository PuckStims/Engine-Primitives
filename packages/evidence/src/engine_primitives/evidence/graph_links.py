"""Explicit shared-origin components; no independence or causality inference."""

from engine_primitives.core import ValidationError
from engine_primitives.relations import DirectedGraph


def shared_origin_components(graph: DirectedGraph, evidence_ids: tuple[str, ...]) -> tuple[tuple[str, ...], ...]:
    """Group linked evidence IDs through duplicate_of or shared_origin edges.

    Direction remains in the graph; this function uses weak connectivity solely
    to find shared provenance clusters. It does not compute coherence scores.
    """
    if not isinstance(graph, DirectedGraph) or not isinstance(evidence_ids, tuple):
        raise ValidationError("graph and tuple of evidence IDs required")
    ids = set(evidence_ids)
    if len(ids) != len(evidence_ids) or any(not isinstance(x, str) or not x for x in ids):
        raise ValidationError("invalid evidence IDs")
    known = {node.node_id for node in graph.nodes}
    if not ids <= known:
        raise ValidationError("evidence ID missing from graph")
    adjacent = {item: set() for item in ids}
    for edge in graph.edges:
        if edge.edge_type in ("duplicate_of", "shared_origin") and edge.source_id in ids and edge.target_id in ids:
            adjacent[edge.source_id].add(edge.target_id)
            adjacent[edge.target_id].add(edge.source_id)
    components = []
    remaining = set(ids)
    while remaining:
        first = min(remaining)
        group = {first}
        pending = [first]
        while pending:
            for neighbor in adjacent[pending.pop()]:
                if neighbor not in group:
                    group.add(neighbor)
                    pending.append(neighbor)
        remaining -= group
        components.append(tuple(sorted(group)))
    return tuple(sorted(components))
