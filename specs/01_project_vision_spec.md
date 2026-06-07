# Specification: Project Vision & Aims Document

## 1. Overview
The goal of this specification is to define the structure and purpose of the `PROJECT_VISION.md` file. The `PROJECT_VISION.md` file must reside in the root directory of the repository and serve as the ultimate source of truth for the project's real-world goals, success metrics, and domain context.

## 2. Usage Rule
The generated `PROJECT_VISION.md` must be included in the context window of all high-level architectural AI prompts, alongside the `AI_CONSTITUTION.md`. This ensures the agent understands the "Why" behind the code and prevents it from over-engineering solutions that do not serve the ultimate goal.

## 3. Required Structure for `PROJECT_VISION.md`
When generating or updating the `PROJECT_VISION.md`, the document must contain the following sections exactly:

### 1. Executive Summary
A concise, two-sentence summary of what the software or pipeline does and who the end-user or stakeholder is.

### 2. Domain Context
The real-world background and justification for the project. For example, explaining the specific ecological challenge, the source of the data, or the strategic rationale driving the research.

### 3. Primary Objectives
Clear bullet points defining exactly what a successful outcome looks like. What artifacts, models, or insights must be produced?

### 4. Success Metrics (KPIs)
Hard numbers and objective thresholds. Examples include target F1-scores, minimum inference speeds, maximum memory usage, or acceptable error rates. 

### 5. Out of Scope (Non-Goals)
Crucial limits for preventing AI scope creep. Explicitly state what the project will NOT do (e.g., "This project will not process video data," or "We are not building a web UI for deployment").

## 4. Tone and Formatting
* The document must be concise, strategic, and objective-focused.
* Avoid highly technical implementation details. Do not list specific library versions, array shapes, or hyperparameter search spaces here; those belong in individual module specifications inside the `specs/` folder.