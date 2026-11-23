"""Select pending near misses and peer successes without double counting."""

import importlib.util
from pathlib import Path
import sys

import pytest

SCRIPTS = Path(__file__).resolve().parents[1] / 'scripts'
sys.path.insert(0, str(SCRIPTS))
spec = importlib.util.spec_from_file_location('expanded_exploration', SCRIPTS / 'prepare_expanded_exploration.py')
builder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(builder)
sys.path.remove(str(SCRIPTS))


def fixtures():
    costs = [1, 2, 3, 4, 5, 0, 1, 6]
    team = [{'instance': f'graph{i}', 'best_cost': str(cost), 'attempted': '60',
             'solved_graphs': str(int(cost == 0))} for i, cost in enumerate(costs, 1)]
    catalog = {'instances': [{'id': f'graph{i}', 'dimension': 100 + i}
                              for i in range(1, len(costs) + 1)]}
    peers = [{'grafo': f'graph{i}.hcp', 'n': str(100 + i), 'abc': '1/2'}
             for i in (1, 4, 5, 6, 7)]
    return team, peers, catalog


def test_union_deduplicates_excludes_solved_and_prioritizes_peer_successes():
    team, peers, catalog = fixtures()
    rows = builder.select_graphs(team, peers + peers, catalog, {'graph7'})
    assert [row['instance'] for row in rows] == ['graph1', 'graph4', 'graph5', 'graph2', 'graph3']
    assert rows[0]['reason'] == 'near_miss_1_to_3+peer_only_success'
    assert rows[1]['reason'] == 'peer_only_success'
    assert rows[-1]['reason'] == 'near_miss_1_to_3'


def test_rejects_external_dimension_mismatch():
    team, peers, catalog = fixtures()
    peers[0]['n'] = '999'
    with pytest.raises(ValueError, match='dimension'):
        builder.select_graphs(team, peers, catalog, set())


def test_rejects_invalid_external_success_count():
    team, peers, catalog = fixtures()
    peers[0]['abc'] = '3/2'
    with pytest.raises(ValueError, match='success count'):
        builder.select_graphs(team, peers, catalog, set())
