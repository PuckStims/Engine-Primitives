"""Typed directed multigraph with deterministic traversal and explicit policies."""

from __future__ import annotations

from dataclasses import dataclass, asdict
from heapq import heappop, heappush
from typing import Any, Iterable, Mapping

from engine_primitives.core import Provenance, ValidationError, canonical_json, nonempty


class GraphConflictError(ValidationError):
    pass


class GraphCycleError(ValidationError):
    pass


@dataclass(frozen=True)
class DirectedNode:
    node_id: str
    kind: str = "entity"
    placeholder: bool = False

    def __post_init__(self):
        nonempty(self.node_id, "node_id")
        nonempty(self.kind, "kind")
        if not isinstance(self.placeholder, bool):
            raise ValidationError("placeholder must be boolean")


@dataclass(frozen=True)
class DirectedEdge:
    edge_id: str
    source_id: str
    target_id: str
    edge_type: str
    provenance: Provenance

    def __post_init__(self):
        for name in ("edge_id", "source_id", "target_id", "edge_type"):
            nonempty(getattr(self, name), name)
        if not isinstance(self.provenance, Provenance):
            raise ValidationError("edge provenance required")


class DirectedGraph:
    def __init__(self, nodes: Iterable[DirectedNode], edges: Iterable[DirectedEdge],
                 *, duplicate_policy: str = "reject", missing_node_policy: str = "reject"):
        if duplicate_policy not in ("reject", "collapse_identical"):
            raise ValidationError("invalid duplicate policy")
        if missing_node_policy not in ("reject", "placeholder"):
            raise ValidationError("invalid missing-node policy")
        node_map: dict[str, DirectedNode] = {}
        for node in nodes:
            if not isinstance(node, DirectedNode):
                raise ValidationError("expected DirectedNode")
            old = node_map.get(node.node_id)
            if old is not None:
                if old != node or duplicate_policy == "reject":
                    raise GraphConflictError("duplicate or conflicting node: " + node.node_id)
            node_map[node.node_id] = node
        edge_map: dict[str, DirectedEdge] = {}
        for edge in edges:
            if not isinstance(edge, DirectedEdge):
                raise ValidationError("expected DirectedEdge")
            old = edge_map.get(edge.edge_id)
            if old is not None:
                if old != edge or duplicate_policy == "reject":
                    raise GraphConflictError("duplicate or conflicting edge: " + edge.edge_id)
            edge_map[edge.edge_id] = edge
            for node_id in (edge.source_id, edge.target_id):
                if node_id not in node_map:
                    if missing_node_policy == "reject":
                        raise ValidationError("missing node: " + node_id)
                    node_map[node_id] = DirectedNode(node_id, "unknown", True)
        self._nodes = tuple(sorted(node_map.values(), key=lambda item: item.node_id))
        self._edges = tuple(sorted(edge_map.values(), key=lambda item: item.edge_id))

    @property
    def nodes(self) -> tuple[DirectedNode, ...]:
        return self._nodes

    @property
    def edges(self) -> tuple[DirectedEdge, ...]:
        return self._edges

    def _known(self, node_id: str) -> None:
        if node_id not in {node.node_id for node in self._nodes}:
            raise ValidationError("unknown node: " + str(node_id))

    def outgoing(self, node_id: str, edge_type: str | None = None) -> tuple[DirectedEdge, ...]:
        self._known(node_id)
        return tuple(edge for edge in self._edges if edge.source_id == node_id and (edge_type is None or edge.edge_type == edge_type))

    def incoming(self, node_id: str, edge_type: str | None = None) -> tuple[DirectedEdge, ...]:
        self._known(node_id)
        return tuple(edge for edge in self._edges if edge.target_id == node_id and (edge_type is None or edge.edge_type == edge_type))

    def reachable(self, start_id: str, edge_type: str | None = None) -> tuple[str, ...]:
        self._known(start_id)
        seen = {start_id}
        pending = [start_id]
        while pending:
            current = pending.pop()
            for edge in self.outgoing(current, edge_type):
                if edge.target_id not in seen:
                    seen.add(edge.target_id)
                    pending.append(edge.target_id)
        return tuple(sorted(seen - {start_id}))

    def cycles(self, edge_type: str | None = None) -> tuple[tuple[str, ...], ...]:
        """Unique simple directed cycles; exponential output in dense graphs."""
        found: set[tuple[str, ...]] = set()
        ids = tuple(node.node_id for node in self._nodes)
        adjacency = {node_id: tuple(sorted({edge.target_id for edge in self.outgoing(node_id, edge_type)})) for node_id in ids}
        for root in ids:
            def visit(current: str, path: tuple[str, ...]) -> None:
                for following in adjacency[current]:
                    if following == root:
                        found.add(path)
                    elif following > root and following not in path:
                        visit(following, path + (following,))
            visit(root, (root,))
        return tuple(sorted(found))

    def dependency_order(self, edge_type: str | None = None) -> tuple[str, ...]:
        """Interpret source -> target as prerequisite -> dependent."""
        ids = tuple(node.node_id for node in self._nodes)
        adjacent = {node_id: set() for node_id in ids}
        degree = {node_id: 0 for node_id in ids}
        for edge in self._edges:
            if edge_type is not None and edge.edge_type != edge_type:
                continue
            if edge.target_id not in adjacent[edge.source_id]:
                adjacent[edge.source_id].add(edge.target_id)
                degree[edge.target_id] += 1
        ready = [node_id for node_id in ids if degree[node_id] == 0]
        from heapq import heapify
        heapify(ready)
        ordered = []
        while ready:
            node_id = heappop(ready)
            ordered.append(node_id)
            for target in sorted(adjacent[node_id]):
                degree[target] -= 1
                if degree[target] == 0:
                    heappush(ready, target)
        if len(ordered) != len(ids):
            raise GraphCycleError("dependency graph has a cycle")
        return tuple(ordered)

    def to_dict(self) -> dict[str, Any]:
        return {"nodes": [asdict(node) for node in self._nodes],
                "edges": [{"edge_id": edge.edge_id, "source_id": edge.source_id,
                           "target_id": edge.target_id, "edge_type": edge.edge_type,
                           "provenance": asdict(edge.provenance)} for edge in self._edges]}

    def to_json(self) -> str:
        return canonical_json(self.to_dict())

    @classmethod
    def from_dict(cls, data: Mapping[str, Any]) -> "DirectedGraph":
        try:
            if not isinstance(data, Mapping) or set(data) != {"nodes", "edges"}:
                raise ValidationError("invalid graph schema")
            return cls((DirectedNode(**row) for row in data["nodes"]),
                       (DirectedEdge(row["edge_id"], row["source_id"], row["target_id"], row["edge_type"],
                                     Provenance(**row["provenance"])) for row in data["edges"]))
        except (TypeError, KeyError) as error:
            raise ValidationError("invalid graph schema") from error
