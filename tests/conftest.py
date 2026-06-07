"""
Pytest configuration and shared fixtures for the ML project.
"""

import os
import random
import tempfile
from pathlib import Path

import numpy as np
import pytest

# Attempt to import ML frameworks to set deterministic seeds if they exist in the environment
try:
    import tensorflow as tf
    HAS_TF = True
except ImportError:
    HAS_TF = False

try:
    import torch
    HAS_TORCH = True
except ImportError:
    HAS_TORCH = False


def pytest_configure(config: pytest.Config) -> None:
    """Configure custom pytest markers."""
    config.addinivalue_line(
        "markers", "slow: mark test as slow to run (e.g., model training or large data processing)"
    )


@pytest.fixture(autouse=True)
def set_random_seeds() -> None:
    """
    Automatically set random seeds before every test to ensure reproducibility.
    This fixture runs automatically without needing to be explicitly requested.
    """
    seed = 42
    os.environ["PYTHONHASHSEED"] = str(seed)
    random.seed(seed)
    np.random.seed(seed)
    
    if HAS_TF:
        tf.random.set_seed(seed)
    
    if HAS_TORCH:
        torch.manual_seed(seed)
        torch.cuda.manual_seed_all(seed)


@pytest.fixture
def temp_data_dir() -> Path:
    """
    Provide a temporary directory path for tests that need to read/write files.
    The directory is automatically cleaned up after the test completes.
    
    Returns:
        Path: A pathlib object pointing to the temporary directory.
    """
    with tempfile.TemporaryDirectory() as tmpdirname:
        yield Path(tmpdirname)


@pytest.fixture
def mock_image_dataset(temp_data_dir: Path) -> Path:
    """
    Create a mock image dataset directory structure for vision pipelines.
    
    Returns:
        Path: The root directory containing 'train' and 'val' subfolders.
    """
    dataset_root = temp_data_dir / "images"
    
    for split in ["train", "val"]:
        for class_name in ["class_a", "class_b"]:
            class_dir = dataset_root / split / class_name
            class_dir.mkdir(parents=True, exist_ok=True)
            
            # Create a dummy text file to act as a placeholder image file
            for i in range(2):
                dummy_file = class_dir / f"mock_image_{i}.jpg"
                dummy_file.touch()
                
    return dataset_root