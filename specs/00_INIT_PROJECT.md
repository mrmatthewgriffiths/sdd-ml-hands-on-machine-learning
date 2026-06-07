# Specification: Project Initialization & Workflow Runbook

## 1. Overview
This document serves as the master checklist and operational guide for initializing a new machine learning project from the SDD (Spec-Driven Development) Template. It outlines the chronological steps for environment setup, strategic alignment, and the iterative development loop.

## 2. Phase 1: Environment & Architecture Setup
Upon cloning this template for a new project, execute the following steps in order:
1. **Initialize Core Environment:** Run `uv sync` in the terminal to build the core Python `.venv` and install the base dependencies.
2. **Add ML Frameworks (Production):** Add the specific machine learning libraries required for this project using `uv` (e.g., `uv add tensorflow-macos tensorflow-metal` or `uv add torch torchvision`).
3. **Configure Documentation (Development):** If MkDocs documentation is required, run `uv add --dev mkdocs-material mkdocstrings[python]` (Note that these may be present in the project.toml file and commented out, in which case you can uncomment them and run `uv sync`), to keep it out of the production build. Then, use Gemini to generate the `mkdocs.yml` based on `specs/mkdocs_spec.md`. 

## 3. Phase 2: Strategic Alignment (The "Why")
Before writing any code or module specifications, you must define the project's real-world objectives.
1. Read `specs/01_project_vision_spec.md`.
2. Create a `PROJECT_VISION.md` file in the **root directory** of the repository following that exact structure.
3. **Prompting Rule:** From this point forward, all high-level architectural prompts to the AI must begin with: *"Please read `PROJECT_VISION.md` and `specs/AI_CONSTITUTION.md`..."*

## 4. Phase 3: The SDD Development Loop (The "How")
This project utilizes a Hybrid Workflow. Do not write core logical `.py` files manually. Follow this iterative loop:
1. **The Sandbox (EDA):** Create a sequentially numbered notebook in `notebooks/` (e.g., `01-eda.ipynb`). Use this to explore data, test visual augmentations, and prototype raw logic.
2. **The Specification:** Once the logic is proven in the notebook, create a markdown specification in the `specs/` folder (e.g., `specs/data_loader.md`). Define the required functions, inputs, and outputs.
3. **AI Generation:** Ask the AI agent to read the new spec, the Constitution, and check `src/utils/` for reusable code. Then, generate the corresponding Python module in the `src/` directory.
4. **The Orchestrator:** Return to a clean Jupyter Notebook (e.g., `02-pipeline.ipynb`) and import the newly generated functions from `src/` to execute the heavy lifting.

## 5. IDE & AI Configuration Requirements
* This workflow requires an LLM with a massive context window to hold the Constitution, Vision, and local module specs simultaneously.
* Ensure the VS Code `Continue.dev` extension is configured to use **Gemini 1.5 Pro** as the primary chat model.