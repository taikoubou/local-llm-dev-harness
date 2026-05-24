# Local LLM Harness Experiment (Aider + Qwen)

This project is a small experimental setup for testing local LLM-driven development using:

- Aider (agent layer)
- Ollama
- Qwen2.5-Coder
- React + TypeScript (Vite)

The goal is not production quality, but to study:
- how local LLMs behave under strict constraints
- how well they can follow scoped task execution
- how agent-style workflows can be structured

---

## Project Structure

- AGENTS.md  
  Rules for AI behavior (strict execution constraints)

- TASK.md  
  Overall project goal (Todo app implementation)

- docs/design.md  
  Architecture and component responsibilities

  - WORK.md  
    Current active task (single source of execution intent)

- src/  
  Application code (React + TypeScript)

---

## Core Idea

This project uses a "harness-based workflow":

Human defines:
- TASK (what to build)
- DESIGN (how it should be structured)
- WORK (what to do now)

AI executes:
- only the current WORK scope
- under strict constraints defined in AGENTS.md

---

## Execution Model

1. Human updates WORK.md
2. Aider reads WORK.md + design context
3. LLM proposes patch
4. Human verifies via build
5. Errors are fed back as minimal correction requests

---

## Key Constraints

- No cross-file modifications unless explicitly allowed
- No refactoring unless requested
- All changes must pass TypeScript build
- Prefer minimal diffs over structural changes

---

## Known Behavior (Local LLM Notes)

Using Qwen2.5-Coder locally may result in:
- occasional over-editing (repair overshoot)
- misinterpretation of diff-style instructions
- weaker constraint adherence compared to hosted models

This is expected and part of the experiment.

---

## Goal of This Experiment

To evaluate:
- whether local LLMs can be used in a controlled dev loop
- how much prompt + structure can compensate for model limitations
- where agent frameworks (like Aider) succeed or fail with small models

---

## Future Extensions

- automated WORK.md update loop
- error-driven task generation
- git-based evaluation logging
- replacement comparison with hosted LLMs (Claude / Codex)

---

## Status

Experimental / learning system (not production-ready))

## How to Run Aider

Start Aider with the following command:

```bash
aider --no-auto-commits --model ollama/qwen2.5-coder:7b


## Recommended Workflow

1. Update WORK.md
2. Run Aider
3. Review diff
4. Run build
5. Commit manually if OK
