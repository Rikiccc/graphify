from abc import ABC, abstractmethod

class Plugin(ABC):

    @abstractmethod
    def identifier(self) -> str:
        """Returns the plugin identifier."""
        ...

    @abstractmethod
    def name(self) -> str:
        """Returns the plugin name."""
        ...