class PluginError(Exception):
    """Base class for all plugin errors."""


class InvalidParameterError(PluginError):
    """Raised when a plugin parameter is missing or has the wrong type."""


class DataSourceError(PluginError):
    """Raised when a data source cannot be read or parsed."""


class VisualizationError(PluginError):
    """Raised when a visualizer cannot render the given graph."""