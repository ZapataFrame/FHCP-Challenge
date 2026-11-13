"""Focused checks for the M6 plan and the batch supervisor."""

from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

from src.cli import batch
from src.cli.benchmark_plan import CONFIG, PROTOCOL, digest, expand_plan, load_config, read_json


ROOT = Path(__file__).resolve().parents[1]


def test_plan_uses_approved_identity_order_and_rejects_unapproved_config(tmp_path):
    config = load_config(ROOT, ROOT / CONFIG)
    for phase, count in (("smoke", 12), ("tuning", 120)):
        trials = expand_plan(config, phase)
        assert trials == expand_plan(config, phase)
        assert [t["ordinal"] for t in trials] == list(range(count))
        assert all(t["trial_id"] == digest(t["identity"]) for t in trials)
        assert [t["trial_id"] for t in trials] == sorted(
            (t["trial_id"] for t in trials),
            key=lambda value: (sha256(f"fhcp-m6-v1\n{phase}\n{value}".encode()).hexdigest(), value),
        )
    selection = {row["algorithm"]: row for row in config["configurations"] if row["config_id"].endswith("-c1")}
    for phase, count in (("evaluation", 720), ("scale", 180), ("verification", 6)):
        assert len(expand_plan(config, phase, selection)) == count
    with pytest.raises(ValueError, match="requires a complete freeze"):
        expand_plan(config, "evaluation")
    invalid = tmp_path / "invalid.json"
    invalid.write_text('{"protocol_id":"x","protocol_id":"y"}')
    with pytest.raises(ValueError, match="Duplicate JSON key"):
        load_config(ROOT, invalid)
    config["phases"]["smoke"]["budget"]["max_evaluations"] = 21
    invalid.write_text(json.dumps(config))
    with pytest.raises(ValueError, match="differs"):
        load_config(ROOT, invalid)


@pytest.fixture
def checkout(tmp_path):
    root = tmp_path / "checkout"
    root.mkdir()
    shutil.copytree(ROOT / "src", root / "src", ignore=shutil.ignore_patterns("__pycache__"))
    for relative in (CONFIG, PROTOCOL, Path("docs/decisions/fhcp-instances.json"), Path(".gitignore")):
        target = root / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / relative, target)
    for name in ("graph1", "graph2"):
        relative = Path("data/raw/FHCPCS") / f"{name}.hcp"
        (root / relative).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / relative, root / relative)
    for command in (["git", "init", "-q"], ["git", "add", "."], [
        "git", "-c", "user.name=FHCP test", "-c", "user.email=fhcp@example.invalid",
        "commit", "-qm", "fixture",
    ]):
        subprocess.run(command, cwd=root, check=True)
    return root


def _start(root):
    return batch.create_batch(root, root / CONFIG, "smoke", min(os.sched_getaffinity(0)))


def _assert_history(path, manifest):
    revision = manifest["revision"]
    current = manifest
    for number in reversed(range(revision)):
        prior = path / "manifest-history" / f"{number:06d}.json"
        assert sha256(prior.read_bytes()).hexdigest() == current["previous_manifest_sha256"]
        current = read_json(prior)
    assert current["status"] == "planned"


def test_preflight_keeps_unstarted_trials_pending(checkout, monkeypatch):
    path = _start(checkout)
    monkeypatch.setattr(batch, "_memory_available", lambda: 1)
    manifest = batch.resume_batch(checkout, path)
    assert manifest["status"] == "incomplete"
    assert all(row["state"] == "pending" and not row["attempts"] for row in manifest["trials"])
    assert manifest["deviations"][-1]["code"] == "insufficient_available_ram"
    assert len(manifest["trials"]) == 12
    assert not batch._git(checkout, "status", "--porcelain")
    _assert_history(path, manifest)


def test_smoke_uses_real_cli_and_resumes_without_duplicates(checkout, monkeypatch):
    path = _start(checkout)
    # Controlled integration fixture. The command-line preflight remains enabled.
    monkeypatch.setattr(batch, "_has_required_memory", lambda *args: True)
    manifest = batch.resume_batch(checkout, path)
    assert manifest["status"] == "complete"
    assert len(manifest["trials"]) == 12
    ids = set()
    for trial in manifest["trials"]:
        attempt, = trial["attempts"]
        assert trial["state"] == "finished" and attempt["outcome"] == "exhausted"
        assert attempt["exit_code"] == 0
        raw = (checkout / attempt["record_path"]).read_bytes()
        assert raw == (checkout / attempt["stdout_path"]).read_bytes()
        record = json.loads(raw)
        assert record["code"]["dirty"] is False
        assert record["run"]["batch_id"] is None
        assert attempt["run_id"] == record["run"]["run_id"]
        assert record["result"]["counters"]["evaluations_completed"] == 20
        ids.add(attempt["attempt_id"])
    assert len(ids) == 12
    resumed = batch.resume_batch(checkout, path)
    assert {a["attempt_id"] for t in resumed["trials"] for a in t["attempts"]} == ids
    _assert_history(path, resumed)


def test_interrupted_reservation_and_diagnostic_retry_keep_original(checkout, monkeypatch):
    path = _start(checkout)
    manifest = read_json(path / "manifest.json")
    trial = manifest["trials"][0]
    monkeypatch.setattr(batch, "_has_required_memory", lambda *args: True)

    def interrupted(*args):
        raise KeyboardInterrupt

    with monkeypatch.context() as context:
        context.setattr(batch, "_execute", interrupted)
        with pytest.raises(KeyboardInterrupt):
            batch.resume_batch(checkout, path)
    saved = read_json(path / "manifest.json")
    original = saved["trials"][0]["attempts"][0]
    assert original["state"] == "started"
    key = original["attempt_id"]
    (path / "attempts" / key / "stdout.partial").write_text("partial data")

    monkeypatch.setattr(batch, "command_for", lambda *args: [sys.executable, "-c", "raise SystemExit(3)"])
    resumed = batch.resume_batch(checkout, path)
    assert resumed["status"] == "incomplete"
    original, = resumed["trials"][0]["attempts"]
    assert original["state"] == "interrupted"
    assert original["stdout_path"].endswith("stdout.partial")
    final = batch.resume_batch(checkout, path, retry_ids=[key], close_ids=[key])
    primary, retry = final["trials"][0]["attempts"]
    assert final["status"] == "complete"
    assert primary["role"] == "primary" and primary["outcome"] == "interrupted"
    assert retry["role"] == "diagnostic_retry" and retry["retry_of"] == key
    assert retry["outcome"] == "runtime_error" and retry["exit_code"] == 3
    assert (checkout / primary["stdout_path"]).read_text() == "partial data"
    assert trial["trial_id"] == final["trials"][0]["trial_id"]


def test_resume_recovers_completed_process_after_write_failure(checkout, monkeypatch):
    path = _start(checkout)
    monkeypatch.setattr(batch, "_has_required_memory", lambda *args: True)
    with monkeypatch.context() as context:
        def fail_once(*args, **kwargs):
            raise OSError("temporary artifact write failure")

        context.setattr(batch, "_finish", fail_once)
        with pytest.raises(OSError, match="temporary artifact write failure"):
            batch.resume_batch(checkout, path)
    interrupted = read_json(path / "manifest.json")
    first = interrupted["trials"][0]["attempts"][0]
    assert interrupted["status"] == "incomplete" and first["state"] == "started"
    assert interrupted["deviations"][-1]["code"] == "batch_error"

    manifest = batch.resume_batch(checkout, path)
    assert manifest["status"] == "complete"
    recovered, = manifest["trials"][0]["attempts"]
    assert recovered["attempt_id"] == first["attempt_id"]
    assert recovered["outcome"] == "exhausted" and recovered["record_sha256"]
    assert any(item["code"] == "batch_error" for item in manifest["deviations"])
    _assert_history(path, manifest)


def test_external_timeout_preserves_partial_output(tmp_path, monkeypatch):
    import fcntl

    attempt = {"command": [sys.executable, "-c", "import time; print('partial', flush=True); time.sleep(30)"],
               "variables": {}}
    with (tmp_path / ".lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        batch._execute(ROOT, tmp_path, attempt, 400_000_000, (lock,))
    terminal = read_json(tmp_path / "process.json")
    assert terminal["outcome"] == "external_timeout"
    assert terminal["signal"] is not None
    assert (tmp_path / "stdout.partial").read_text().strip() == "partial"
