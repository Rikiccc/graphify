from typing import Dict, Optional

from graph_api.models.attributes import AttributeMixin, AttributeValue


class Edge(AttributeMixin):

    def __init__(self, id: str,
                 source_id: str,
                 target_id: str,
                 attributes: Optional[Dict[str, AttributeValue]] = None,
                 ) -> None:
        """Initializes an edge with its endpoints and attributes."""
        super().__init__(attributes)
        self._id = id
        self._source_id = source_id
        self._target_id = target_id

    @property
    def id(self) -> str:
        """Returns the edge ID."""
        return self._id

    @property
    def source_id(self) -> str:
        """Returns the source node ID."""
        return self._source_id

    @property
    def target_id(self) -> str:
        """Returns the target node ID."""
        return self._target_id

    def __eq__(self, other: object) -> bool:
        """Checks whether two edges are equal."""
        if not isinstance(other, Edge):
            return NotImplemented
        return (
                self._id == other._id
                and self._source_id == other._source_id
                and self._target_id == other._target_id
                and self._attributes == other._attributes
        )

    def __hash__(self) -> int:
        """Returns the edge hash."""
        return hash(self._id)

    def __repr__(self) -> str:
        """Returns the detailed string representation of the edge."""
        return (
            f"Edge(id={self._id!r}, source_id={self._source_id!r}, "
            f"target_id={self._target_id!r}, attributes={self._attributes!r})"
        )

    def __str__(self) -> str:
        """Returns a readable string representation of the edge."""
        return f"Edge {self._id}: {self._source_id} -> {self._target_id}"