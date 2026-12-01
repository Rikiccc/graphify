from abc import abstractmethod
from typing import Any, List

from graph_api.services.plugin import Plugin

from graph_api.models import Graph


class DataSourcePlugin(Plugin):

    def required_parameters(self) -> List[str]:
        """Returns the required parameters."""
        return []

    @abstractmethod
    def load(self, **kwargs: Any) -> "Graph":
        """Loads a graph from the data source.

        Raises:
            InvalidParameterError: If a required parameter is missing or has the wrong type.
            DataSourceError: If the data source cannot be read or parsed.
        """