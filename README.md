# Graphify

**A modular, plugin-based platform for loading, exploring, manipulating, and interactively visualizing graphs from multiple data sources.**

Graphify is a graph visualization and exploration platform designed to make working with complex graph structures intuitive and extensible. It provides a unified graph model, a flexible plugin architecture, and multiple visualization techniques that allow users to explore and manipulate graph data through an interactive web interface.

The platform is designed around modularity and extensibility, allowing new data sources and visualization methods to be integrated without modifying the core application.

## Overview

Graphify separates graph processing, data loading, and visualization into independent components. This architecture makes it possible to extend the platform with new functionality while keeping the core implementation independent of specific data formats and visualization techniques.

The application consists of four main components:

- **Core Platform** – Responsible for graph manipulation, graph operations, plugin discovery, and communication between components.
- **Data Source Plugins** – Load and parse external data sources and transform them into a unified graph representation.
- **Visualizer Plugins** – Provide different ways of rendering graph structures.
- **Web Application** – Provides an interactive interface for loading, exploring, searching, filtering, and manipulating graphs.

## Features

### Graph Model and Manipulation

- Support for directed and undirected graphs.
- Support for cyclic and acyclic graph structures.
- Support for connected and disconnected graphs.
- Generic nodes and edges with dynamically defined attributes.
- Strongly typed attribute values, including integers, floating-point numbers, strings, and dates.
- Graph operations for creating, modifying, and removing nodes and edges.

### Interactive Graph Visualization

Graphify provides three synchronized visualization modes:

- **Main View** – Interactive graph canvas supporting zooming, panning, dragging, and inspecting individual nodes.
- **Tree View** – Hierarchical representation of graph structures with dynamically expandable and collapsible nodes.
- **Bird View** – Minimap providing an overview of the entire graph and the currently visible viewport.

The platform supports multiple visualization styles through independent visualizer plugins.

### Search and Filtering

- Search graph nodes by attribute names and values.
- Filter nodes using comparison operators (`==`, `!=`, `>`, `>=`, `<`, `<=`).
- Automatically validate filter values against attribute types.
- Generate subgraphs based on search and filtering operations.
- Apply multiple search and filtering operations successively.
- Synchronize results across all visualization modes.

### Plugin Architecture

Graphify uses an extensible plugin architecture to separate data loading and graph visualization from the core platform.

**Data Source Plugins**

Plugins responsible for parsing external data and converting it into graph structures.

Potential supported sources include:

- JSON
- XML
- CSV
- YAML
- HTML
- RDF
- File systems

**Visualizer Plugins**

Plugins responsible for rendering graph structures using different visual representations.

Initial implementations include:

- Simple Visualizer – Displays graph nodes using lightweight graphical elements.
- Block Visualizer – Displays nodes as blocks containing their attributes.

New plugins can be developed independently by implementing the interfaces provided by the Graphify API.

### Workspace Management

- Load multiple graphs from different data sources.
- Create and manage multiple workspaces.
- Maintain independent search and filter states for each workspace.
- Switch between loaded graphs without losing their individual contexts.

### Command Line Interface

An integrated terminal provides an additional way to interact with the currently active graph.

Supported operations are intended to include:

- Creating, editing, and deleting nodes.
- Creating, editing, and deleting edges.
- Searching and filtering graph structures.
- Clearing the current graph.

## Architecture

Graphify follows a modular architecture based on separation of concerns and object-oriented design principles.

```text
Graphify/
│
├── api/
│   └── Graph and plugin interfaces
│
├── platform/
│   └── Core graph functionality
│
├── data_source_plugins/
│   ├── json_source/
│   └── xml_source/
│
├── visualizer_plugins/
│   ├── simple_visualizer/
│   └── block_visualizer/
│
└── graphify/
    └── Web application
```

### Component Responsibilities

| Component | Responsibility |
|---|---|
| API | Defines graph models and plugin interfaces |
| Platform | Handles graph operations and plugin communication |
| Data Source Plugins | Parse external data into graph models |
| Visualizer Plugins | Generate graph visualizations |
| Web Application | Provides the user interface and integrates all components |

The API acts as a shared dependency between the platform and plugins. Both data source and visualizer plugins implement the interfaces defined by this API.

This allows the core platform to communicate with plugins without depending on their concrete implementations.

## Technology Stack

The project is built around the following technologies:

- **Python** – Core application logic and plugin development.
- **Django / Flask** – Web application framework.
- **JavaScript** – Interactive frontend functionality.
- **D3.js** – Graph visualization and rendering.
- **HTML & CSS** – User interface.
- **pytest** – Automated testing.

## Getting Started

### Prerequisites

Before setting up Graphify, make sure you have installed:

- Python 3.11+
- pip
- Git
- A modern web browser

### Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Graphify.git
cd Graphify
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Linux and macOS:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

Install the individual components in editable mode as required:

```bash
pip install -e ./api
pip install -e ./platform
pip install -e ./data_source_plugins/json_source
pip install -e ./data_source_plugins/xml_source
pip install -e ./visualizer_plugins/simple_visualizer
pip install -e ./visualizer_plugins/block_visualizer
```

### Running the Application

```bash
# Application startup command will be added here.
```

Detailed installation instructions and configuration options will be maintained as the project evolves.

## Design Principles

Graphify is developed with the following principles in mind:

- **Modularity** – Each component has a clearly defined responsibility.
- **Extensibility** – New data sources and visualization methods can be added through plugins.
- **Reusability** – The core platform is independent of the web framework and can be integrated into other Python applications.
- **Separation of Concerns** – Graph manipulation, data parsing, and visualization are handled independently.
- **Developer Experience** – Plugin interfaces should be intuitive, well-documented, and easy to implement.
- **Maintainability** – The architecture should make individual components easy to test, modify, and extend.

## Development Roadmap

- [ ] Implement the generic graph data model.
- [ ] Define the shared API and plugin interfaces.
- [ ] Implement the core graph manipulation platform.
- [ ] Implement automatic plugin discovery and loading.
- [ ] Develop initial data source plugins.
- [ ] Develop Simple and Block visualizer plugins.
- [ ] Implement the interactive Main View.
- [ ] Implement synchronized Tree View and Bird View.
- [ ] Implement graph search and filtering.
- [ ] Implement workspace management.
- [ ] Add the integrated command-line interface.
- [ ] Write automated tests and documentation.
- [ ] Improve visualization performance and usability.

## Project Status

Graphify is under active development.

New features, improvements, and additional plugins will be introduced incrementally as the platform evolves.# Graph Explorer

<short description: application for graph visualization with a plugin architecture>

## Team
- Member 1 (GitHub: @...)
- Member 2 (GitHub: @...)
- Member 3 (GitHub: @...)
- Member 4 (GitHub: @...)

## Project structure
| Folder | Python package | Description |
|---|---|---|
| `api` | `graph_api` | Graph model and plugin abstractions |
| `platform` | `graph_core` | Core: plugin recognition, search, filter, communication |
| `data_source_plugin-1`, `data_source_plugin-2` | TBD | Data source plugins |
| `simple_visualizer`, `block_visualizer` | TBD | Visualizer plugins |
| `graph_explorer` | - | Web application |
| `docs` | - | Class diagram and documentation |

## Setup
    python3 -m venv venv
    source venv/bin/activate        # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    pip install ./api ./platform

## Running tests
    python -m unittest discover -s platform -t platform

## Git workflow
Trunk-based development: one `main` branch, `feature-<name>` and `bugfix-<name>` branches,
pull requests, every commit message starts with `#<issue-number>`.
