import unittest

from graph_api.exceptions import (
    DuplicateIdError,
    EdgeNotFoundError,
    NodeInUseError,
    NodeNotFoundError, DuplicateEdgeError,
)
from graph_api.models import Edge, Graph, Node


def make_graph(directed=True):
    graph = Graph(directed)
    for node_id in ("a", "b", "c"):
        graph.add_node(Node(node_id))
    return graph


def ids(items):
    return sorted(item.id for item in items)


class GraphNodesTest(unittest.TestCase):

    def test_directed_flag(self):
        self.assertTrue(Graph().directed)
        self.assertTrue(Graph(True).directed)
        self.assertFalse(Graph(False).directed)

    def test_add_and_get_node(self):
        graph = Graph()
        node = Node("a")
        graph.add_node(node)
        self.assertIs(graph.get_node("a"), node)
        self.assertTrue(graph.has_node("a"))
        self.assertEqual(len(graph), 1)

    def test_duplicate_node_raises(self):
        graph = make_graph()
        with self.assertRaises(DuplicateIdError):
            graph.add_node(Node("a"))

    def test_get_missing_node_raises(self):
        with self.assertRaises(NodeNotFoundError):
            Graph().get_node("missing")

    def test_has_node_false_for_missing(self):
        self.assertFalse(Graph().has_node("missing"))

    def test_nodes_keep_insertion_order(self):
        graph = Graph()
        for node_id in ("c", "a", "b"):
            graph.add_node(Node(node_id))
        self.assertEqual([n.id for n in graph.nodes], ["c", "a", "b"])

    def test_remove_node(self):
        graph = make_graph()
        graph.remove_node("a")
        self.assertFalse(graph.has_node("a"))
        self.assertEqual(len(graph), 2)

    def test_remove_missing_node_raises(self):
        with self.assertRaises(NodeNotFoundError):
            Graph().remove_node("missing")

    def test_remove_connected_node_raises(self):
        graph = make_graph()
        graph.add_edge(Edge("e1", "a", "b"))
        for node_id in ("a", "b"):
            with self.assertRaises(NodeInUseError):
                graph.remove_node(node_id)
        self.assertTrue(graph.has_node("a"))

    def test_remove_node_after_its_edges_are_removed(self):
        graph = make_graph()
        graph.add_edge(Edge("e1", "a", "b"))
        graph.remove_edge("e1")
        graph.remove_node("a")
        self.assertFalse(graph.has_node("a"))

    def test_disconnected_graph(self):
        graph = make_graph()
        graph.add_edge(Edge("e1", "a", "b"))
        self.assertEqual(len(graph), 3)
        self.assertEqual(graph.edges_of("c"), [])


class GraphEdgesTest(unittest.TestCase):

    def test_add_and_get_edge(self):
        graph = make_graph()
        edge = Edge("e1", "a", "b")
        graph.add_edge(edge)
        self.assertIs(graph.get_edge("e1"), edge)
        self.assertEqual(graph.edges, [edge])

    def test_edge_with_missing_source_raises(self):
        with self.assertRaises(NodeNotFoundError):
            make_graph().add_edge(Edge("e1", "x", "b"))

    def test_edge_with_missing_target_raises(self):
        with self.assertRaises(NodeNotFoundError):
            make_graph().add_edge(Edge("e1", "a", "x"))

    def test_failed_add_edge_leaves_graph_unchanged(self):
        graph = make_graph()
        with self.assertRaises(NodeNotFoundError):
            graph.add_edge(Edge("e1", "a", "x"))
        self.assertEqual(graph.edges, [])
        self.assertEqual(graph.edges_of("a"), [])

    def test_duplicate_edge_raises(self):
        graph = make_graph()
        graph.add_edge(Edge("e1", "a", "b"))
        with self.assertRaises(DuplicateIdError):
            graph.add_edge(Edge("e1", "b", "c"))

    def test_get_missing_edge_raises(self):
        with self.assertRaises(EdgeNotFoundError):
            Graph().get_edge("missing")

    def test_remove_edge(self):
        graph = make_graph()
        graph.add_edge(Edge("e1", "a", "b"))
        graph.remove_edge("e1")
        self.assertEqual(graph.edges, [])
        self.assertEqual(graph.edges_of("a"), [])
        self.assertEqual(graph.edges_of("b"), [])

    def test_remove_missing_edge_raises(self):
        with self.assertRaises(EdgeNotFoundError):
            Graph().remove_edge("missing")

    def test_edges_of_returns_incoming_and_outgoing(self):
        graph = make_graph()
        graph.add_edge(Edge("e1", "a", "b"))
        graph.add_edge(Edge("e2", "c", "a"))
        self.assertEqual(ids(graph.edges_of("a")), ["e1", "e2"])
        self.assertEqual(ids(graph.edges_of("b")), ["e1"])

    def test_edges_of_missing_node_raises(self):
        with self.assertRaises(NodeNotFoundError):
            Graph().edges_of("missing")

    def test_opposite_edges_in_directed_graph_are_separate(self):
        graph = make_graph(directed=True)
        graph.add_edge(Edge("e1", "a", "b"))
        graph.add_edge(Edge("e2", "b", "a"))
        self.assertEqual(len(graph.edges), 2)

    def test_self_loop_is_allowed(self):
        graph = make_graph()
        graph.add_edge(Edge("loop", "a", "a"))
        self.assertEqual(ids(graph.edges_of("a")), ["loop"])
        self.assertEqual(ids(graph.neighbors("a")), ["a"])

    def test_cycle_is_allowed(self):
        graph = make_graph()
        graph.add_edge(Edge("e1", "a", "b"))
        graph.add_edge(Edge("e2", "b", "c"))
        graph.add_edge(Edge("e3", "c", "a"))
        self.assertEqual(len(graph.edges), 3)
        self.assertEqual(ids(graph.neighbors("c")), ["a"])


class GraphNeighborsTest(unittest.TestCase):

    def test_directed_follows_outgoing_edges_only(self):
        graph = make_graph(directed=True)
        graph.add_edge(Edge("e1", "a", "b"))
        self.assertEqual(ids(graph.neighbors("a")), ["b"])
        self.assertEqual(graph.neighbors("b"), [])

    def test_undirected_follows_both_directions(self):
        graph = make_graph(directed=False)
        graph.add_edge(Edge("e1", "a", "b"))
        self.assertEqual(ids(graph.neighbors("a")), ["b"])
        self.assertEqual(ids(graph.neighbors("b")), ["a"])

    def test_neighbors_of_missing_node_raises(self):
        with self.assertRaises(NodeNotFoundError):
            Graph().neighbors("missing")


class GraphSubgraphTest(unittest.TestCase):

    def build(self):
        graph = make_graph()
        graph.get_node("a").set_attribute("age", 10)
        graph.add_edge(Edge("e1", "a", "b"))
        graph.add_edge(Edge("e2", "b", "c"))
        return graph

    def test_subgraph_keeps_only_edges_between_selected_nodes(self):
        sub = self.build().subgraph(["a", "b"])
        self.assertEqual(ids(sub.nodes), ["a", "b"])
        self.assertEqual(ids(sub.edges), ["e1"])

    def test_subgraph_preserves_direction_flag(self):
        self.assertTrue(self.build().subgraph(["a"]).directed)
        undirected = make_graph(directed=False)
        self.assertFalse(undirected.subgraph(["a"]).directed)

    def test_subgraph_is_a_deep_copy(self):
        graph = self.build()
        sub = graph.subgraph(["a", "b"])
        self.assertIsNot(sub.get_node("a"), graph.get_node("a"))
        sub.get_node("a").set_attribute("age", 99)
        self.assertEqual(graph.get_node("a").get_attribute("age"), 10)

    def test_subgraph_does_not_change_original(self):
        graph = self.build()
        graph.subgraph(["a"])
        self.assertEqual(len(graph), 3)
        self.assertEqual(len(graph.edges), 2)

    def test_subgraph_with_missing_node_raises(self):
        with self.assertRaises(NodeNotFoundError):
            self.build().subgraph(["a", "missing"])

    def test_empty_subgraph(self):
        sub = self.build().subgraph([])
        self.assertEqual(len(sub), 0)
        self.assertEqual(sub.edges, [])

    def test_subgraph_can_be_modified_independently(self):
        graph = self.build()
        sub = graph.subgraph(["a", "b"])
        sub.remove_edge("e1")
        self.assertEqual(ids(graph.edges), ["e1", "e2"])


class GraphCopyAndClearTest(unittest.TestCase):

    def test_copy_has_same_content_but_is_independent(self):
        graph = make_graph()
        graph.add_edge(Edge("e1", "a", "b"))
        duplicate = graph.copy()
        self.assertEqual(ids(duplicate.nodes), ids(graph.nodes))
        self.assertEqual(ids(duplicate.edges), ids(graph.edges))
        self.assertIsNot(duplicate.get_node("a"), graph.get_node("a"))
        duplicate.remove_edge("e1")
        self.assertEqual(len(graph.edges), 1)

    def test_clear(self):
        graph = make_graph()
        graph.add_edge(Edge("e1", "a", "b"))
        graph.clear()
        self.assertEqual(len(graph), 0)
        self.assertEqual(graph.edges, [])

    def test_graph_is_reusable_after_clear(self):
        graph = make_graph()
        graph.clear()
        graph.add_node(Node("a"))
        self.assertTrue(graph.has_node("a"))

class GraphUndirectedTest(unittest.TestCase):

    def test_second_edge_between_same_nodes_is_rejected(self):
        graph = make_graph(directed=False)
        graph.add_edge(Edge("e1", "a", "b"))
        for edge in (Edge("e2", "a", "b"), Edge("e3", "b", "a")):
            with self.assertRaises(DuplicateEdgeError):
                graph.add_edge(edge)
        self.assertEqual(len(graph.edges), 1)

    def test_self_loop_only_once(self):
        graph = make_graph(directed=False)
        graph.add_edge(Edge("l1", "a", "a"))
        with self.assertRaises(DuplicateEdgeError):
            graph.add_edge(Edge("l2", "a", "a"))

    def test_edge_can_be_added_again_after_removal(self):
        graph = make_graph(directed=False)
        graph.add_edge(Edge("e1", "a", "b"))
        graph.remove_edge("e1")
        graph.add_edge(Edge("e2", "b", "a"))
        self.assertEqual(len(graph.edges), 1)


class GraphOrderAndEqualityTest(unittest.TestCase):

    def test_subgraph_keeps_insertion_order(self):
        graph = Graph()
        for node_id in ("c", "a", "b", "d"):
            graph.add_node(Node(node_id))
        sub = graph.subgraph(["d", "b", "c"])
        self.assertEqual([n.id for n in sub.nodes], ["c", "b", "d"])

    def test_edges_of_keeps_insertion_order(self):
        graph = make_graph()
        graph.add_edge(Edge("e2", "a", "b"))
        graph.add_edge(Edge("e1", "c", "a"))
        self.assertEqual([e.id for e in graph.edges_of("a")], ["e2", "e1"])

    def test_equality(self):
        first, second = make_graph(), make_graph()
        first.add_edge(Edge("e1", "a", "b"))
        self.assertNotEqual(first, second)
        second.add_edge(Edge("e1", "a", "b"))
        self.assertEqual(first, second)
        self.assertNotEqual(make_graph(True), make_graph(False))

    def test_copy_equals_original(self):
        graph = make_graph()
        graph.add_edge(Edge("e1", "a", "b"))
        self.assertEqual(graph.copy(), graph)

    def test_str_and_repr(self):
        graph = make_graph(directed=False)
        self.assertEqual(str(graph), "Undirected graph with 3 nodes and 0 edges")
        self.assertIn("directed=False", repr(graph))


if __name__ == "__main__":
    unittest.main()