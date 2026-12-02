"""Tests for setup.sh and JSON configuration template consistency."""

import json
from pathlib import Path

from aibrain_singapore.config import BrainConfig

REPO_ROOT = Path(__file__).resolve().parent.parent


def test_setup_sh_targets_config_json():
    setup_text = (REPO_ROOT / "setup.sh").read_text(encoding="utf-8")
    assert ".aibrain-singapore/config.json" in setup_text
    assert "config.json.template" in setup_text
    assert "config.toml" not in setup_text


def test_config_json_template_loads_via_brain_config(tmp_path):
    template_path = REPO_ROOT / "config.json.template"
    assert template_path.exists()
    data = json.loads(template_path.read_text(encoding="utf-8"))

    (tmp_path / "config.json").write_text(json.dumps(data), encoding="utf-8")
    cfg = BrainConfig(config_dir=tmp_path)
    assert cfg.collection_name == data["collection_name"]
    assert cfg.compressed_collection_name == data["compressed_collection_name"]
    assert cfg.topic_wings == data["topic_wings"]
