from typing import Dict, Optional

from graph_api.models.attributes import AttributeMixin, AttributeValue


class Node(AttributeMixin):
    def __init__(self, id: str, attributes: Optional[Dict[str, AttributeValue]] = None) -> None:
        """Initializes a node with its id and attributes."""
        super().__init__(attributes)
        self._id = id

    @property
    def id(self) -> str:
        """Returns the node ID."""
        return self._id

    def __eq__(self, other: object) -> bool:
        """Checks whether two nodes are equal."""
        if not isinstance(other, Node):
            return NotImplemented
        return self._id == other._id and self._attributes == other._attributes

    def __hash__(self) -> int:
        """Returns the node hash."""
        return hash(self._id)

    def __repr__(self) -> str:
        """Returns the detailed string representation of the node."""
        return f"Node(id={self._id!r}, attributes={self._attributes!r})"

    def __str__(self) -> str:
        """Returns a readable string representation of the node."""
        return f"Node {self._id}"