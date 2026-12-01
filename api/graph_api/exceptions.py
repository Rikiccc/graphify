class GraphError(Exception):
    """Base class for all graph model errors."""


class DuplicateIdError(GraphError):
    """Raised when a node or edge with the same id already exists."""


class NodeNotFoundError(GraphError):
    """Raised when a node id does not exist in the graph."""


class EdgeNotFoundError(GraphError):
    """Raised when an edge id does not exist in the graph."""


class NodeInUseError(GraphError):
    """Raised when removing a node that is still connected by edges."""


class InvalidAttributeError(GraphError, TypeError):
    """Raised when an attribute name or value has an unsupported type."""


class DuplicateEdgeError(GraphError):
    """Raised when an undirected graph already has an edge between two nodes."""