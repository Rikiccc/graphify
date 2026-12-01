"""Names of the entry point groups used to register plugins.

A plugin registers itself in its ``pyproject.toml`` under one of these groups, e.g.::

    [project.entry-points."graph.datasource"]
    json_datasource = "json_datasource.plugin:JsonDataSource"

DATASOURCE_GROUP is the group of data source plugins, and VISUALIZER_GROUP
is the group of visualizer plugins. The platform looks plugins up by these names.
"""

DATASOURCE_GROUP = "graph.datasource"
VISUALIZER_GROUP = "graph.visualizer"