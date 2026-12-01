import unittest

from graph_api.services import (
    DataSourceError,
    DataSourcePlugin,
    InvalidParameterError,
    PluginError,
    VisualizationError,
    VisualizerPlugin,
)


class _FailingSource(DataSourcePlugin):
    def identifier(self): return "failing"
    def name(self): return "Failing"
    def required_parameters(self): return ["path"]

    def load(self, **kwargs):
        if "path" not in kwargs:
            raise InvalidParameterError("path is required")
        raise DataSourceError("cannot parse")


class _FailingVisualizer(VisualizerPlugin):
    def identifier(self): return "failing"
    def name(self): return "Failing"
    def display(self, graph, **kwargs): raise VisualizationError("cannot render")


class ServiceExceptionsTest(unittest.TestCase):

    def test_all_errors_derive_from_plugin_error(self):
        for error in (InvalidParameterError, DataSourceError, VisualizationError):
            self.assertTrue(issubclass(error, PluginError))

    def test_plugin_error_is_an_exception(self):
        self.assertTrue(issubclass(PluginError, Exception))

    def test_data_source_missing_parameter(self):
        with self.assertRaises(InvalidParameterError):
            _FailingSource().load()

    def test_data_source_parse_failure(self):
        with self.assertRaises(DataSourceError):
            _FailingSource().load(path="x.json")

    def test_visualizer_failure(self):
        with self.assertRaises(VisualizationError):
            _FailingVisualizer().display(None)

    def test_platform_can_catch_any_plugin_failure(self):
        calls = (
            lambda: _FailingSource().load(),
            lambda: _FailingSource().load(path="x.json"),
            lambda: _FailingVisualizer().display(None),
        )
        for call in calls:
            with self.assertRaises(PluginError):
                call()

    def test_required_parameters_are_declared(self):
        self.assertEqual(_FailingSource().required_parameters(), ["path"])


if __name__ == "__main__":
    unittest.main()