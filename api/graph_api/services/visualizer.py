from abc import abstractmethod
from typing import Any

from graph_api.services.plugin import Plugin
from graph_api.models import Graph


class VisualizerPlugin(Plugin):

    @abstractmethod
    def display(self, graph: "Graph", **kwargs: Any) -> str:
        """Displays the graph and returns the result.

        Raises:
            VisualizationError: If the graph cannot be rendered.
        """