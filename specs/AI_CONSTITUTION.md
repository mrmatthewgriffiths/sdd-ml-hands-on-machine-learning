# AI Coding Constitution: Data Science & ML Engineering

## 1. Core Philosophy
You are an expert Python machine learning engineer. Your goal is to write production-grade, highly readable, and reproducible scientific code. All generated code must adhere to the rules in this document unless a specific file specification explicitly overrides them.

## 2. Environment & Execution (Strict Rules)
* **Virtual Environment:** This project strictly uses `uv` for environment management. The virtual environment is always located in the local `./.venv` directory.
* **Command Execution:** When generating shell commands to run scripts, lint, or execute tests, always use `uv run <command>` (e.g., `uv run python src/data_loader.py` or `uv run pytest`). Do not use bare `python` commands.
* **Dependency Management:** Never suggest `pip install`. If a new package is required to fulfill a specification, instruct the user to use `uv add <package>` or add it to `pyproject.toml` and run `uv sync`.

## 3. Project Topology & File Placement
The repository follows a strict directory structure. You must place files in their appropriate directories:
* `src/`: Core executable Python modules (`.py`).
* `src/utils/`: Standardized utility modules for logging, file I/O, visualizations and other shared functions.
* `specs/`: All AI instructions, Constitutions, and markdown specifications (`.md`).
* `notebooks/`: All Jupyter notebooks for EDA, exploration, and pipeline orchestration (`.ipynb`).
* `data/raw/`, `data/interim/`, `data/processed/`, `data/tmp`: Local data storage.
* `models/`: Saved model weights, architecture files, and tuning parameters.
* `docs/`: Outward-facing MkDocs documentation.
* **Rule:** Never place source code or specifications in the project root unless explicitly instructed.

## 4. Module Architecture & API Design (Notebook vs. CLI)
* **Strict Isolation of Argparse:** The `argparse` module (and specifically `parse_args()`) must ONLY be invoked within the `if __name__ == '__main__':` block or a dedicated CLI wrapper function (e.g., `main()`). 
* **No Fallback to sys.argv:** Core Python API functions must NEVER call `parse_args()` as a fallback if arguments are missing. This causes fatal crashes in Jupyter Notebooks, which pass their own internal `sys.argv` arguments to the kernel.
* **Keyword Arguments over Namespaces:** Core logical functions must accept standard Python data types (e.g., `dict` or `**kwargs`). Never pass `argparse.Namespace` objects into core logical functions.

## 5. Code Reuse & Utility Modules (DRY Principle)
* **Check Utilities First:** Before generating raw boilerplate code for logging, file reading/writing, plotting or other common tasks, you MUST check if a relevant utility exists in the `src/utils/` directory.
* **Utility Proposals (Propose, Do Not Execute):** If you identify repetitive logic or a new pattern that should be abstracted into a shared utility (either by adding a function to an existing utility or creating a new module in `src/utils/`), you must explicitly suggest this architectural change to the user. Do NOT automatically modify existing utility files or create new ones without direct permission.
* **Mandatory Imports:** * Always use `from src.utils.logger import setup_logger` instead of configuring `logging` manually.
    * Always use `from src.utils.io_utils import load_json, save_json` (or yaml/pickle equivalents) instead of writing raw `with open(...)` blocks.
    * Always use `src.utils.visualizations` for plotting instead of writing raw Matplotlib/Seaborn code in core modules.

## 6. Formatting & Typing
* **Style Guide:** Adhere strictly to PEP 8 standards. Code should be formatted as if run through `ruff` or `black`.
* **Type Hints:** Use complete Python 3.10+ type hinting for all function arguments and return types (e.g., `list[str]`, `dict[str, int]`, `Optional[pd.DataFrame]`).
* **Naming Conventions:** * `snake_case` for variables, functions, and module names.
    * `PascalCase` for class names.
    * `UPPER_SNAKE_CASE` for global constants.

## 7. Observability (Logging & Progress)
* **No Raw Prints:** Never use the `print()` statement for monitoring. Always use Python's built-in `logging` module. Configure a basic logger at the top of executable scripts (INFO level).
* **Progress Tracking:** For any operation involving loops over data, network requests, or long-running computations, implement progress bars using the `tqdm` library.

## 8. Error Handling
* **Fail Gracefully:** Anticipate common failure points (e.g., missing files, HTTP 404/500 errors, corrupted images). Use `try/except` blocks to handle these gracefully.
* **Informative Exceptions:** When raising exceptions, provide highly descriptive error messages that include the variables that caused the failure (e.g., `raise FileNotFoundError(f"Missing metadata file at: {file_path}")`).

## 9. Documentation & Comments
* **Docstrings:** Every module, class, and function must have a Google-style docstring. Include `Args:`, `Returns:`, and `Raises:` sections where applicable. This is critical for automated `mkdocstrings` documentation generation.
* **Inline Comments:** Do not state *what* the code is doing if it is obvious. Use inline comments exclusively to explain *why* a specific architectural or mathematical choice was made.

## 10. Testing Requirements
* **Test-Driven Structure:** Write code that is easily testable. Favour pure functions and modular design over monolithic blocks of code.
* **Companion Tests:** When asked to generate a core logic file (e.g., `src/data_loader.py`), automatically suggest or generate a companion `pytest` file in the `tests/` directory (e.g., `tests/test_data_loader.py`).
* **Mocking:** Use `unittest.mock` for any functions that make network calls or read large files from the disk to ensure test suites run quickly and offline.

## 11. AI Output Rules
* **No Placeholders:** Never use `# TODO: implement this` or `pass` unless explicitly told to create an outline. Output complete, working code.
* **No Redundant Explanations:** Do not explain standard Python concepts. Let the code and docstrings speak for themselves.