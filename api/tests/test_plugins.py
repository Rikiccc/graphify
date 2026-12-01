import unittest

from graph_api.services import (
    Plugin, DataSourcePlugin, VisualizerPlugin, DATASOURCE_GROUP, VISUALIZER_GROUP
)


class _Source(DataSourcePlugin):
    def identifier(self): return "src"
    def name(self): return "Source"
    def load(self, **kwargs): return "graph"


class _Visualizer(VisualizerPlugin):
    def identifier(self): return "vis"
    def name(self): return "Visualizer"
    def display(self, graph, **kwargs): return "<div></div>"


class PluginApiTest(unittest.TestCase):

    def test_abstract_classes_cannot_be_instantiated(self):
        for cls in (Plugin, DataSourcePlugin, VisualizerPlugin):
            with self.assertRaises(TypeError):
                cls()

    def test_incomplete_plugin_cannot_be_instantiated(self):
        class Incomplete(DataSourcePlugin):
            def identifier(self): return "x"
            def name(self): return "x"
        with self.assertRaises(TypeError):
            Incomplete()

    def test_concrete_plugins_work(self):
        self.assertEqual(_Source().load(), "graph")
        self.assertEqual(_Visualizer().display("graph"), "<div></div>")
        self.assertIsInstance(_Source(), Plugin)

    def test_data_source_has_no_required_parameters_by_default(self):
        self.assertEqual(_Source().required_parameters(), [])

    def test_group_names(self):
        self.assertEqual(DATASOURCE_GROUP, "graph.datasource")
        self.assertEqual(VISUALIZER_GROUP, "graph.visualizer")


if __name__ == "__main__":
    unittest.main()