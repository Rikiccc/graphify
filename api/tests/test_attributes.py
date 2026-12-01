import unittest
from datetime import date

from graph_api.exceptions import InvalidAttributeError
from graph_api.models import AttributeMixin, validate_attribute


class _Holder(AttributeMixin):
    pass


class ValidateAttributeTest(unittest.TestCase):

    def test_supported_types_are_accepted(self):
        for value in (1, 1.5, "text", date(2024, 1, 31)):
            validate_attribute("key", value)

    def test_invalid_attribute_is_also_a_type_error(self):
        with self.assertRaises(TypeError):
            validate_attribute("key", [1])

    def test_bool_is_rejected(self):
        with self.assertRaises(InvalidAttributeError):
            validate_attribute("key", True)

    def test_unsupported_types_are_rejected(self):
        for value in (None, [1], {"a": 1}, (1, 2), b"bytes"):
            with self.assertRaises(InvalidAttributeError):
                validate_attribute("key", value)

    def test_name_must_be_a_string(self):
        for name in (1, None, ("a",)):
            with self.assertRaises(InvalidAttributeError):
                validate_attribute(name, 1)


class AttributeMixinTest(unittest.TestCase):

    def test_attributes_property_returns_a_copy(self):
        holder = _Holder()
        holder.attributes["age"] = [1, 2]
        self.assertEqual(holder.attributes, {})

    def test_attributes_setter_validates_and_replaces(self):
        holder = _Holder()
        holder.set_attribute("old", 1)
        holder.attributes = {"new": 2}
        self.assertEqual(holder.attributes, {"new": 2})
        with self.assertRaises(TypeError):
            holder.attributes = {"bad": None}
        self.assertEqual(holder.attributes, {"new": 2})

    def test_set_and_get(self):
        holder = _Holder()
        holder.set_attribute("age", 25)
        self.assertEqual(holder.get_attribute("age"), 25)

    def test_value_types_are_preserved(self):
        holder = _Holder()
        holder.set_attribute("born", date(2000, 5, 17))
        holder.set_attribute("height", 1.8)
        self.assertIsInstance(holder.get_attribute("born"), date)
        self.assertIsInstance(holder.get_attribute("height"), float)

    def test_get_missing_returns_default(self):
        holder = _Holder()
        self.assertIsNone(holder.get_attribute("missing"))
        self.assertEqual(holder.get_attribute("missing", 7), 7)

    def test_set_overwrites(self):
        holder = _Holder()
        holder.set_attribute("age", 25)
        holder.set_attribute("age", 26)
        self.assertEqual(holder.get_attribute("age"), 26)

    def test_set_invalid_value_raises_and_keeps_state(self):
        holder = _Holder()
        with self.assertRaises(InvalidAttributeError):
            holder.set_attribute("age", [1])
        self.assertNotIn("age", holder.attributes)

    def test_remove(self):
        holder = _Holder()
        holder.set_attribute("age", 25)
        holder.remove_attribute("age")
        self.assertIsNone(holder.get_attribute("age"))

    def test_remove_missing_does_nothing(self):
        _Holder().remove_attribute("missing")


if __name__ == "__main__":
    unittest.main()
