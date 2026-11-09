"""Small in-memory graph fixtures, independent of FHCP files and readers."""

import pytest

from src.graphs import Graph


@pytest.fixture
def example_graph():
    """The nonconsecutive-label example accepted in contract #17."""
    return Graph(
        [10, 20, 30, 40, 50],
        [(10, 20), (20, 30), (30, 40), (40, 50), (10, 50), (10, 30), (20, 40)],
    )
