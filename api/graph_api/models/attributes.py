from datetime import date
from typing import Dict, Optional, Union

from graph_api.exceptions import InvalidAttributeError

AttributeValue = Union[int, float, str, date]

_SUPPORTED_TYPES = (int, float, str, date)


def validate_attribute(name: object, value: object) -> None:
    """Validates an attribute name and value."""
    if not isinstance(name, str):
        raise InvalidAttributeError(f"Attribute name must be str, got {type(name).__name__}")
    if isinstance(value, bool) or not isinstance(value, _SUPPORTED_TYPES):
        raise InvalidAttributeError(
            f"Attribute '{name}' has unsupported type {type(value).__name__}; "
            f"allowed: int, float, str, date"
        )


class AttributeMixin:

    def __init__(self, attributes: Optional[Dict[str, AttributeValue]] = None) -> None:
        """Initializes the object with the given attributes."""
        self._attributes: Dict[str, AttributeValue] = {}
        self.attributes = attributes or {}

    @property
    def attributes(self) -> Dict[str, AttributeValue]:
        """Returns a copy of the object's attributes."""
        return dict(self._attributes)

    @attributes.setter
    def attributes(self, attributes: Dict[str, AttributeValue]) -> None:
        """Sets the object's attributes after validation."""
        for name, value in attributes.items():
            validate_attribute(name, value)
        self._attributes = dict(attributes)

    def set_attribute(self, name: str, value: AttributeValue) -> None:
        """Adds or updates an attribute."""
        validate_attribute(name, value)
        self._attributes[name] = value

    def get_attribute(self, name: str, default: Optional[AttributeValue] = None) -> Optional[AttributeValue]:
        """Returns an attribute or the default value if it does not exist."""
        return self._attributes.get(name, default)

    def remove_attribute(self, name: str) -> None:
        """Removes an attribute if it exists."""
        self._attributes.pop(name, None)