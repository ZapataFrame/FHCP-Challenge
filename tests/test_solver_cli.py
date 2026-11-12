"""Individual solver selection, metadata and rejected configuration."""

from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

from src.cli import __main__ as cli

ROOT = Path(__file__).resolve().parents[1]
COMMON = ['--instance', 'graph1', '--seed', '17', '--max-evaluations', '20']


def test_each_solver_emits_its_metadata_and_a_verified_attempt(cli_solver_case, tmp_path):
    name, flags, family, unit, module = cli_solver_case
    proc = subprocess.run(
        [sys.executable, '-m', 'src.cli', *COMMON, '--algorithm', name, *flags, '--output-dir', str(tmp_path)],
        cwd=ROOT, capture_output=True, text=True, encoding='utf-8', timeout=30,
    )
    assert proc.returncode == 0, proc.stderr
    assert proc.stderr == ''
    record = json.loads(proc.stdout)
    procedure = record['procedure']
    assert procedure['family'] == family
    assert procedure['iteration_unit'] == unit
    assert record['result']['counters']['iteration_unit'] == unit
    assert procedure['implementation_version'] == 'sha256:' + sha256((ROOT / 'src/algorithms' / module).read_bytes()).hexdigest()
    assert procedure['initialization'] and procedure['tie_policy']
    if name in ('de', 'pso'):
        assert procedure['decoder_version'] == 'sha256:' + sha256((ROOT / 'src/algorithms/real_keys.py').read_bytes()).hexdigest()
    else:
        assert procedure['decoder_version'] is None
    assert record['instance']['id'] == 'graph1'
    assert record['instance']['sha256']
    assert record['result']['status'] in ('success', 'exhausted')
    assert record['result']['counters']['evaluations_started'] <= 20
    saved = tmp_path / record['run']['run_id'] / 'run.json'
    assert json.loads(saved.read_text()) == record


def test_foreign_parameters_are_rejected_before_loading(cli_solver_case, monkeypatch, capsys):
    name, flags, family, unit, _ = cli_solver_case
    foreign = ['--ant-count', '4'] if name == 'abc' else ['--source-count', '4']
    def unexpected_load(*args, **kwargs):
        raise AssertionError('Loading started before configuration validation.')

    monkeypatch.setattr(cli, 'load_fhcp_graph', unexpected_load)
    assert cli.main([*COMMON, '--algorithm', name, *flags, *foreign]) == 2
    record = json.loads(capsys.readouterr().out)
    assert record['procedure']['family'] == family
    assert record['result']['error']['code'] == 'incompatible_parameter'
    assert record['result']['counters']['evaluations_started'] == 0
    assert record['result']['counters']['iteration_unit'] == unit
    assert record['procedure']['parameters'] is None


def test_invalid_budget_retains_selected_unit_and_parameters(cli_solver_case, capsys):
    name, flags, family, unit, _ = cli_solver_case
    assert cli.main([*COMMON, '--algorithm', name, *flags, '--max-evaluations', '0']) == 2
    record = json.loads(capsys.readouterr().out)
    assert record['procedure']['family'] == family
    assert record['procedure']['parameters'] is not None
    assert record['result']['error']['code'] == 'invalid_budget'
    assert record['result']['counters']['iteration_unit'] == unit


def test_missing_parameters_return_an_attempt_for_the_selected_solver(cli_solver_case, capsys):
    name, _, family, unit, _ = cli_solver_case
    assert cli.main([*COMMON, '--algorithm', name]) == 2
    record = json.loads(capsys.readouterr().out)
    assert record['procedure']['family'] == family
    assert record['result']['error']['code'] == 'missing_parameter'
    assert record['result']['counters']['iteration_unit'] == unit
