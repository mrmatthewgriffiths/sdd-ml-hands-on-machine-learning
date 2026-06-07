# Specification: MkDocs Project Documentation Site

## 1. Overview
The goal of this module is to initialize and maintain an outward-facing project documentation site using `mkdocs`, the `Material for MkDocs` theme, and `mkdocstrings`. The documentation must automatically pull docstrings from the `src/` directory.

## 2. Technical Requirements
* **Frameworks:** `mkdocs`, `mkdocs-material`, `mkdocstrings[python]`
* **Environment:** These are development dependencies. They should be added via `uv add --dev mkdocs-material mkdocstrings[python]`.
* **Command Execution:** The local server should be run via `uv run mkdocs serve`.

## 3. Configuration Setup (`mkdocs.yml`)
If `mkdocs.yml` does not exist in the project root, generate it with the following structure:
* **Site Name:** Dynamically pull from the project folder name or `pyproject.toml`.
* **Theme:** `material` with the `slate` (dark) primary color scheme.
* **Plugins:** * `search`
    * `mkdocstrings`: Configure the `handlers.python.paths` to point to `["src"]` so it can find the local modules.
* **Navigation (`nav`):**
    * Home (`index.md`)
    * Pipeline Architecture (`architecture.md`)
    * API Reference (Nested group for `src/` modules)

## 4. Documentation Generation Strategy
When instructed to "update documentation", the AI must:
1.  Read the current `src/` directory to identify all active Python modules (e.g., `data_loader.py`, `train_model.py`).
2.  Create or update a corresponding `.md` file in the `docs/api/` directory for each module.
3.  Inject the `mkdocstrings` identifier into these files. For example, the `docs/api/train_model.md` file should simply contain `::: src.train_model` to trigger the automatic docstring pulling.
4.  Update the `nav` section of `mkdocs.yml` to ensure all new API pages are linked in the sidebar.

## 5. Acceptance Criteria
* The AI must not duplicate the Python code inside the markdown files; it must rely strictly on the `:::` mkdocstrings syntax.
* The `docs/index.md` must be kept in sync with the project's root `README.md`.