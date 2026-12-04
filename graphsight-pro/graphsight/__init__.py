"""graphsight: local viewer for agent retrieval traces.

Usage:

    graphsight path/to/trace_state.json

Serves the bundled Graphsight Studio UI locally and opens the trace in the
browser. No backend, no accounts, no network calls beyond localhost.
"""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("graphsight-pro")
except PackageNotFoundError:  # Running directly from an uninstalled checkout.
    __version__ = "unknown"
