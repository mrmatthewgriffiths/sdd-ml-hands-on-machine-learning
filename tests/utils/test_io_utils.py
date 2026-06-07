"""
Tests for the file input/output utilities.
"""

import json
from pathlib import Path

import pytest
import yaml

from src.utils.io_utils import (
    load_json,
    load_pickle,
    load_yaml,
    save_json,
    save_pickle,
)


def test_json_roundtrip(temp_data_dir: Path) -> None:
    """Ensure data can be saved and loaded from JSON without data loss."""
    file_path = temp_data_dir / "config.json"
    data = {"learning_rate": 0.001, "layers": [1, 2, 3]}
    
    save_json(data, file_path)
    loaded_data = load_json(file_path)
    
    assert file_path.exists()
    assert loaded_data == data


def test_load_json_file_not_found() -> None:
    """Ensure loading a missing JSON file raises the correct exception."""
    with pytest.raises(FileNotFoundError):
        load_json("nonexistent_path.json")


def test_load_json_invalid_format(temp_data_dir: Path) -> None:
    """Ensure loading a corrupted JSON file raises a decode error."""
    file_path = temp_data_dir / "bad.json"
    file_path.write_text("{bad_json: True")
    
    with pytest.raises(json.JSONDecodeError):
        load_json(file_path)


def test_yaml_load(temp_data_dir: Path) -> None:
    """Ensure YAML files are parsed correctly."""
    file_path = temp_data_dir / "config.yaml"
    file_path.write_text("model:\n  name: efficientnet\n  epochs: 10")
    
    data = load_yaml(file_path)
    assert data["model"]["name"] == "efficientnet"
    assert data["model"]["epochs"] == 10


def test_pickle_roundtrip(temp_data_dir: Path) -> None:
    """Ensure complex Python objects can be pickled and unpickled."""
    file_path = temp_data_dir / "history.pkl"
    # Simulating a Keras history object dict
    data = {"loss": [0.5, 0.4, 0.3], "val_loss": [0.6, 0.5, 0.4]}
    
    save_pickle(data, file_path)
    loaded_data = load_pickle(file_path)
    
    assert file_path.exists()
    assert loaded_data == data