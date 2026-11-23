"""Freeze a deduplicated near-miss/peer-success selection without running solvers."""

import argparse
import csv
from datetime import UTC, datetime
import io
from pathlib import Path
import shutil
from uuid import uuid4

from run_parallel_exploration import ROOT, check_plan
from src.cli.campaign_evidence import atomic_json, file_hash
from src.cli.distributed_campaign import _saved_rows
from src.cli.distributed_plan import digest, read_json


def select_graphs(team_rows, peer_rows, catalog, previously_solved):
    team = {row['instance']: row for row in team_rows}
    entries = {entry['id']: entry for entry in catalog['instances']}
    peers = set()
    for row in peer_rows:
        name = row['grafo'].removesuffix('.hcp')
        if int(row['n']) != entries[name]['dimension']:
            raise ValueError(f'Peer dimension differs: {name}')
        for key, value in row.items():
            if key in ('grafo', 'n'):
                continue
            successes, attempts = map(int, value.split('/'))
            if not 0 <= successes <= attempts or attempts < 1:
                raise ValueError(f'Invalid peer success count: {name}')
            if successes:
                peers.add(name)
    known_solved = previously_solved | {
        name for name, row in team.items() if int(row['solved_graphs']) > 0}
    candidates = set()
    for name, row in team.items():
        cost = int(row['best_cost']) if row['best_cost'] else None
        if name not in known_solved and (cost in (1, 2, 3) or name in peers):
            candidates.add(name)
    if peers - set(team):
        raise ValueError('Peer graph absent from team coverage table')

    def priority(name):
        raw = team[name]['best_cost']
        return (name not in peers, int(raw) if raw else float('inf'), int(name[5:]))

    return [{
        'instance': name, 'baseline_best_cost': team[name]['best_cost'],
        'baseline_attempted': int(team[name]['attempted']),
        'peer_reported_success': name in peers,
        'reason': '+'.join(reason for reason, applies in (
            ('near_miss_1_to_3', team[name]['best_cost'] in ('1', '2', '3')),
            ('peer_only_success', name in peers)) if applies),
    } for name in sorted(candidates, key=priority)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--team-table', type=Path, required=True)
    parser.add_argument('--peer-table', type=Path, action='append', required=True)
    parser.add_argument('--prior-plan', type=Path, required=True)
    parser.add_argument('--prior-results', type=Path, required=True)
    parser.add_argument('--prior-root', type=Path, required=True)
    parser.add_argument('--output-dir', type=Path,
                        default=ROOT / 'experiments/configs/near-miss-expanded-v4')
    args = parser.parse_args()
    output = args.output_dir.resolve()
    if not output.is_relative_to(ROOT) or output.exists():
        parser.error('Use a new output directory within this checkout')
    base = read_json(ROOT / 'experiments/configs/near-miss-12-repair-v4-10x30.json')
    check_plan(base)
    prior_plan = read_json(args.prior_plan)
    if digest({k: v for k, v in prior_plan.items() if k != 'plan_sha256'}) != prior_plan['plan_sha256']:
        raise ValueError('Prior plan digest differs')
    prior_rows = _saved_rows(prior_plan, prior_plan['member'], args.prior_results,
                             root=args.prior_root, recover=False)
    certified = [row for row in prior_rows if row['certified_success']]
    solved = {row['instance'] for row in certified}
    # Read each input once: selection and preserved bytes must match exactly.
    sources = [('team.csv', args.team_table), *[
        (f'peer-{i}.csv', path) for i, path in enumerate(args.peer_table, 1)]]
    contents = {name: path.read_bytes() for name, path in sources}
    rows = {name: list(csv.DictReader(io.StringIO(data.decode('utf-8-sig'))))
            for name, data in contents.items()}
    catalog = read_json(ROOT / 'docs/decisions/fhcp-catalog.json')
    selection = select_graphs(rows['team.csv'],
                              [row for name, data in rows.items() if name != 'team.csv' for row in data],
                              catalog, solved)
    if not selection:
        raise ValueError('No pending graphs selected')
    entries = {entry['id']: entry for entry in catalog['instances']}
    catalog['instances'] = [entries[row['instance']] for row in selection]
    catalog['purpose'] = 'Exploratory v4 near-miss and peer-only selection; original bytes unchanged'
    output.mkdir(parents=True)
    inputs = output / 'inputs'
    inputs.mkdir()
    for name, data in contents.items():
        (inputs / name).write_bytes(data)
    atomic_json(output / 'catalog.json', catalog)
    with (output / 'selection.csv').open('w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(selection[0]))
        writer.writeheader()
        writer.writerows(selection)
    shutil.copy2(__file__, output / 'selection-builder.py')
    atomic_json(output / 'prior-certified-successes.json', certified)
    atomic_json(output / 'selection-provenance.json', {
        'rule': 'unsolved AND (team best cost in 1..3 OR peer reported success)',
        'order': 'peer successes first, then cost, then numeric graph ID',
        'inputs': [{'snapshot': f'inputs/{name}', 'original_path': str(path.resolve()),
                    'sha256': file_hash(inputs / name)} for name, path in sources],
        'prior_plan_sha256': prior_plan['plan_sha256'],
        'prior_results': str(args.prior_results.resolve()),
        'prior_certification_snapshot_sha256': file_hash(output / 'prior-certified-successes.json'),
        'excluded_prior_certified_graphs': sorted(solved),
        'peer_successes_are_reported_not_independently_certified': True,
        'selection_sha256': file_hash(output / 'selection.csv'),
    })
    plan = {key: value for key, value in base.items() if key != 'plan_sha256'}
    plan.update({
        'campaign_id': str(uuid4()), 'created_utc': datetime.now(UTC).isoformat(),
        'output_prefix': 'near-miss-expanded-v4',
        'purpose': 'Exploratory optimized v4 on previously used near misses and peer-reported successes',
        'catalog': {'path': (output / 'catalog.json').relative_to(ROOT).as_posix(),
                    'sha256': file_hash(output / 'catalog.json')},
        'instances': catalog['instances'],
        'assignments': {base['member']: [row['instance'] for row in selection]},
        'goal_distinct_solved_graphs': len(selection),
        'expected_attempts': len(selection) * len(base['solvers']) * len(base['seeds']),
        'selection_provenance': {
            'path': (output / 'selection-provenance.json').relative_to(ROOT).as_posix(),
            'sha256': file_hash(output / 'selection-provenance.json')},
    })
    plan['plan_sha256'] = digest(plan)
    check_plan(plan)
    atomic_json(output / 'plan.json', plan)
    print(f"Prepared {len(selection)} graphs, {plan['expected_attempts']} attempts: {output / 'plan.json'}")


if __name__ == '__main__':
    main()
