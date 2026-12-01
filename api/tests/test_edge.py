import unittest

from graph_api.exceptions import InvalidAttributeError
from graph_api.models import Edge


class EdgeTest(unittest.TestCase):

    def test_fields(self):
        edge = Edge("e1", "a", "b")
        self.assertEqual((edge.id, edge.source_id, edge.target_id), ("e1", "a", "b"))
        self.assertEqual(edge.attributes, {})

    def test_attributes_are_not_shared_between_edges(self):
        first, second = Edge("e1", "a", "b"), Edge("e2", "a", "b")
        first.set_attribute("weight", 1.5)
        self.assertEqual(second.attributes, {})

    def test_valid_initial_attributes(self):
        edge = Edge("e1", "a", "b", {"weight": 2.5, "label": "friends"})
        self.assertEqual(edge.get_attribute("weight"), 2.5)

    def test_invalid_initial_attribute_raises(self):
        with self.assertRaises(InvalidAttributeError):
            Edge("e1", "a", "b", {"weight": None})

    def test_set_invalid_attribute_raises(self):
        with self.assertRaises(InvalidAttributeError):
            Edge("e1", "a", "b").set_attribute("weight", {"x": 1})


    def test_fields_are_read_only(self):
        edge = Edge("e1", "a", "b")
        for field_name in ("id", "source_id", "target_id"):
            with self.assertRaises(AttributeError):
                setattr(edge, field_name, "x")

    def test_equality_and_str(self):
        self.assertEqual(Edge("e1", "a", "b"), Edge("e1", "a", "b"))
        self.assertNotEqual(Edge("e1", "a", "b"), Edge("e1", "b", "a"))
        self.assertEqual(str(Edge("e1", "a", "b")), "Edge e1: a -> b")

if __name__ == "__main__":
    unittest.main()