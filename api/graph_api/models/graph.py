from copy import deepcopy
from typing import Dict, Iterable, List

from graph_api.exceptions import (
    DuplicateEdgeError,
    DuplicateIdError,
    EdgeNotFoundError,
    NodeInUseError,
    NodeNotFoundError,
)
from graph_api.models.edge import Edge
from graph_api.models.node import Node


class Graph:

    def __init__(self, directed: bool = True) -> None:
        """Initializes an empty graph."""
        self._directed = directed
        self._nodes: Dict[str, Node] = {}
        self._edges: Dict[str, Edge] = {}
        self._incident: Dict[str, Dict[str, None]] = {}

    @property
    def directed(self) -> bool:
        """Returns whether the graph is directed."""
        return self._directed

    @property
    def nodes(self) -> List[Node]:
        """Returns all nodes in the graph."""
        return list(self._nodes.values())

    @property
    def edges(self) -> List[Edge]:
        """Returns all edges in the graph."""
        return list(self._edges.values())

    def __len__(self) -> int:
        """Returns the number of nodes in the graph."""
        return len(self._nodes)

    def __eq__(self, other: object) -> bool:
        """Checks whether two graphs are equal."""
        if not isinstance(other, Graph):
            return NotImplemented
        return (
                self._directed == other._directed
                and self._nodes == other._nodes
                and self._edges == other._edges
        )

    __hash__ = None

    def __repr__(self) -> str:
        """Returns the detailed string representation of the graph."""
        return f"Graph(directed={self._directed}, nodes={len(self._nodes)}, edges={len(self._edges)})"

    def __str__(self) -> str:
        """Returns a readable string representation of the graph."""
        kind = "Directed" if self._directed else "Undirected"
        return f"{kind} graph with {len(self._nodes)} nodes and {len(self._edges)} edges"

    def add_node(self, node: Node) -> None:
        """Adds a node to the graph.

        Raises:
            DuplicateIdError: If a node with the same id already exists.
        """
        if node.id in self._nodes:
            raise DuplicateIdError(f"Node '{node.id}' already exists")
        self._nodes[node.id] = node
        self._incident[node.id] = {}

    def get_node(self, node_id: str) -> Node:
        """Returns a node by its id.

        Raises:
            NodeNotFoundError: If the node does not exist.
        """
        try:
            return self._nodes[node_id]
        except KeyError:
            raise NodeNotFoundError(f"Node '{node_id}' not found") from None

    def has_node(self, node_id: str) -> bool:
        """Checks whether a node exists in the graph."""
        return node_id in self._nodes

    def remove_node(self, node_id: str) -> None:
        """Removes a node from the graph.

        Raises:
            NodeNotFoundError: If the node does not exist.
            NodeInUseError: If edges are still attached to the node.
        """
        self.get_node(node_id)
        if self._incident[node_id]:
            raise NodeInUseError(f"Node '{node_id}' still has edges; remove them first")
        del self._nodes[node_id]
        del self._incident[node_id]

    def add_edge(self, edge: Edge) -> None:
        """Adds an edge to the graph.

        Raises:
            DuplicateIdError: If an edge with the same id already exists.
            NodeNotFoundError: If the source or target node does not exist.
            DuplicateEdgeError: If the graph is undirected and the two nodes are already connected by an edge.
        """
        if edge.id in self._edges:
            raise DuplicateIdError(f"Edge '{edge.id}' already exists")
        self.get_node(edge.source_id)
        self.get_node(edge.target_id)
        if not self._directed and self._connected(edge.source_id, edge.target_id):
            raise DuplicateEdgeError(
                f"Nodes '{edge.source_id}' and '{edge.target_id}' are already connected"
            )
        self._edges[edge.id] = edge
        self._incident[edge.source_id][edge.id] = None
        self._incident[edge.target_id][edge.id] = None

    def get_edge(self, edge_id: str) -> Edge:
        """Returns an edge by its id.

        Raises:
            EdgeNotFoundError: If the edge does not exist.
        """
        try:
            return self._edges[edge_id]
        except KeyError:
            raise EdgeNotFoundError(f"Edge '{edge_id}' not found") from None

    def remove_edge(self, edge_id: str) -> None:
        """Removes an edge from the graph.

        Raises:
            EdgeNotFoundError: If the edge does not exist.
        """
        edge = self.get_edge(edge_id)
        del self._edges[edge_id]
        self._incident[edge.source_id].pop(edge_id, None)
        self._incident[edge.target_id].pop(edge_id, None)

    def edges_of(self, node_id: str) -> List[Edge]:
        """Returns all edges connected to a node.

        Raises:
            NodeNotFoundError: If the node does not exist.
        """
        self.get_node(node_id)
        return [self._edges[edge_id] for edge_id in self._incident[node_id]]

    def neighbors(self, node_id: str) -> List[Node]:
        """Returns the neighbors of a node.

        Raises:
            NodeNotFoundError: If the node does not exist.
        """
        result: List[Node] = []
        for edge in self.edges_of(node_id):
            if edge.source_id == node_id:
                result.append(self._nodes[edge.target_id])
            elif not self._directed:
                result.append(self._nodes[edge.source_id])
        return result

    def subgraph(self, node_ids: Iterable[str]) -> "Graph":
        """Creates a subgraph containing the specified nodes and their edges.

        Raises:
            NodeNotFoundError: If any of the ids does not exist.
        """
        ids = set(node_ids)
        for node_id in ids:
            self.get_node(node_id)
        sub = Graph(self._directed)
        for node in self._nodes.values():
            if node.id in ids:
                sub.add_node(deepcopy(node))
        for edge in self._edges.values():
            if edge.source_id in ids and edge.target_id in ids:
                sub.add_edge(deepcopy(edge))
        return sub

    def copy(self) -> "Graph":
        """Returns a deep copy of the graph."""
        return self.subgraph(self._nodes.keys())

    def clear(self) -> None:
        """Removes all nodes and edges from the graph."""
        self._nodes.clear()
        self._edges.clear()
        self._incident.clear()

    def _connected(self, first_id: str, second_id: str) -> bool:
        """Checks whether two nodes are connected by an edge."""
        wanted = {first_id, second_id}
        for edge_id in self._incident[first_id]:
            edge = self._edges[edge_id]
            if {edge.source_id, edge.target_id} == wanted:
                return True
        return False