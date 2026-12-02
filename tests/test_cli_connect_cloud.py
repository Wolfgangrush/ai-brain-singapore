"""Tests for the connect-cloud CLI subcommand."""

import builtins
import json
import sys

from aibrain_singapore import cli, connect_local


def test_connect_cloud_writes_provider_config(tmp_path, monkeypatch):
    cfg_file = tmp_path / "config.json"
    monkeypatch.setattr(connect_local, "CONFIG_DIR", tmp_path)
    monkeypatch.setattr(connect_local, "CONFIG_FILE", cfg_file)
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "aibrain-singapore",
            "connect-cloud",
            "--provider",
            "deepseek",
            "--cloud-warning-acknowledged",
        ],
    )

    cli.main()

    assert cfg_file.exists()
    data = json.loads(cfg_file.read_text())
    assert data["ai_provider"] == "deepseek"


def test_connect_cloud_aborts_without_acknowledgement(tmp_path, monkeypatch):
    cfg_file = tmp_path / "config.json"
    monkeypatch.setattr(connect_local, "CONFIG_DIR", tmp_path)
    monkeypatch.setattr(connect_local, "CONFIG_FILE", cfg_file)
    monkeypatch.setattr(builtins, "input", lambda _prompt="": "no")
    monkeypatch.setattr(
        sys,
        "argv",
        ["aibrain-singapore", "connect-cloud", "--provider", "anthropic"],
    )

    cli.main()

    assert not cfg_file.exists()
