import unittest
from datetime import date

from graph_api.exceptions import InvalidAttributeError
from graph_api.models import Node


class NodeTest(unittest.TestCase):

    def test_defaults(self):
        node = Node("a")
        self.assertEqual(node.id, "a")
        self.assertEqual(node.attributes, {})

    def test_attributes_are_not_shared_between_nodes(self):
        first, second = Node("a"), Node("b")
        first.set_attribute("age", 1)
        self.assertEqual(second.attributes, {})

    def test_valid_initial_attributes(self):
        node = Node("a", {"name": "Alice", "age": 25, "born": date(2000, 1, 1)})
        self.assertEqual(node.get_attribute("name"), "Alice")

    def test_invalid_initial_attribute_raises(self):
        with self.assertRaises(InvalidAttributeError):
            Node("a", {"tags": ["x"]})

    def test_set_invalid_attribute_raises(self):
        with self.assertRaises(InvalidAttributeError):
            Node("a").set_attribute("flag", True)

    def test_id_is_read_only(self):
        with self.assertRaises(AttributeError):
            Node("a").id = "b"

    def test_equality_and_repr(self):
        self.assertEqual(Node("a", {"x": 1}), Node("a", {"x": 1}))
        self.assertNotEqual(Node("a", {"x": 1}), Node("a", {"x": 2}))
        self.assertNotEqual(Node("a"), Node("b"))
        self.assertIn("'a'", repr(Node("a")))
        self.assertEqual(str(Node("a")), "Node a")

if __name__ == "__main__":
    unittest.main()