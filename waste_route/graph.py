"""Weighted undirected graph representation for city roads."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List, Tuple


@dataclass(frozen=True, order=True)
class Edge:
    """A road connecting two collection points."""

    weight: float
    source: str
    destination: str


class WeightedGraph:
    """Adjacency-list graph where vertices are bins and weights are distances."""

    def __init__(self) -> None:
        self._adjacency: Dict[str, Dict[str, float]] = {}

    def add_vertex(self, vertex: str) -> None:
        """Add a collection point if it is not already present."""
        self._adjacency.setdefault(vertex, {})

    def add_edge(self, source: str, destination: str, weight: float) -> None:
        """Add a two-way road with a positive distance."""
        if weight <= 0:
            raise ValueError("Road distance must be positive.")
        if source == destination:
            raise ValueError("A road must connect two different locations.")

        self.add_vertex(source)
        self.add_vertex(destination)
        self._adjacency[source][destination] = weight
        self._adjacency[destination][source] = weight

    @property
    def vertices(self) -> List[str]:
        """Return vertices in insertion order for predictable console output."""
        return list(self._adjacency)

    def neighbors(self, vertex: str) -> Iterable[Tuple[str, float]]:
        """Return all directly connected locations and road distances."""
        return self._adjacency[vertex].items()

    def edges(self) -> List[Edge]:
        """Return each undirected road exactly once."""
        result: List[Edge] = []
        seen = set()
        for source, neighbors in self._adjacency.items():
            for destination, weight in neighbors.items():
                road = frozenset((source, destination))
                if road not in seen:
                    result.append(Edge(weight, source, destination))
                    seen.add(road)
        return result

    def __len__(self) -> int:
        return len(self._adjacency)