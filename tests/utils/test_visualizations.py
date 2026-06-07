"""
Tests for the visualization utilities.

Uses unittest.mock.patch to intercept plt.show() so the test suite
does not hang waiting for a user to close the plotting windows.
"""

from pathlib import Path
from unittest.mock import patch

import numpy as np

from src.utils.visualizations import (
    plot_confusion_matrix,
    plot_training_history,
    set_project_style,
)


def test_set_project_style() -> None:
    """Ensure the styling function executes without raising matplotlib/seaborn errors."""
    try:
        set_project_style()
    except Exception as e:
        pytest.fail(f"set_project_style raised an exception: {e}")


@patch("matplotlib.pyplot.show")
def test_plot_training_history_saves_file(mock_show, temp_data_dir: Path) -> None:
    """Ensure the history plotter generates and saves a figure to disk."""
    history_dict = {
        "loss": [0.5, 0.4],
        "val_loss": [0.6, 0.5],
        "accuracy": [0.8, 0.9],
        "val_accuracy": [0.7, 0.8],
    }
    save_path = temp_data_dir / "training_curves.png"
    
    plot_training_history(history_dict, save_path=save_path)
    
    assert save_path.exists()
    mock_show.assert_called_once()


@patch("matplotlib.pyplot.show")
def test_plot_confusion_matrix_saves_file(mock_show, temp_data_dir: Path) -> None:
    """Ensure the confusion matrix plotter generates and saves a figure to disk."""
    cm = np.array([[50, 2, 0], [1, 45, 4], [0, 5, 40]])
    class_names = ["warthog", "zebra", "empty"]
    save_path = temp_data_dir / "confusion_matrix.png"
    
    plot_confusion_matrix(cm, class_names, save_path=save_path)
    
    assert save_path.exists()
    mock_show.assert_called_once()