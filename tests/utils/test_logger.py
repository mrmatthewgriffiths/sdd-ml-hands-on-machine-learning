"""
Tests for the standard logging utility.
"""

import logging
from pathlib import Path

from src.utils.logger import setup_logger


def test_setup_logger_console_only() -> None:
    """Ensure the logger initializes correctly with only a console handler."""
    logger = setup_logger("test_console_logger")
    
    assert isinstance(logger, logging.Logger)
    assert logger.level == logging.INFO
    assert len(logger.handlers) == 1
    assert isinstance(logger.handlers[0], logging.StreamHandler)


def test_setup_logger_with_file(temp_data_dir: Path) -> None:
    """Ensure the logger attaches a file handler when a path is provided."""
    log_file = temp_data_dir / "test_run.log"
    logger = setup_logger("test_file_logger", log_file=log_file)
    
    assert len(logger.handlers) == 2
    
    # Verify a FileHandler was created and the parent directory exists
    file_handlers = [h for h in logger.handlers if isinstance(h, logging.FileHandler)]
    assert len(file_handlers) == 1
    assert log_file.parent.exists()