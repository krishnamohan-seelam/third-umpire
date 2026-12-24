# Third Umpire

## Goal

A cricket stats analyst agent, built with the help of AI agents. It answers natural-language questions about cricket by generating SQL, running it against a cricket dataset, and explaining the result in plain text.

The main theme of this project is to demonstrate how to apply AI engineering practices (think, design, spec, code, review, evaluate) and how to get reliable, repeatable output from them.

## Example

Illustrative only; the agent is not implemented yet.

```text
Q: How many centuries did Virat Kohli score in Tests?

SQL:    SELECT COUNT(*) FROM innings WHERE player = 'Virat Kohli' AND format = 'Test' AND runs >= 100;
Result: 30
Answer: Virat Kohli scored 30 Test centuries.
```

This answer passes only if the SQL result equals the gold result (execution accuracy) and every number in the answer text appears in the query result (receipt).

## Concepts

- Agentic loop: the agent gathers context, plans, edits, runs tools and checks results, repeating until done.
- Instruction file (CLAUDE.md / AGENTS.md): short, versioned project rules the agent reads every session.
- Constitution: a few testable principles every spec and task must respect.
- [ADR](https://adr.github.io/) (architecture decision record): one-page record of context, decision and consequences. Never deleted, only superseded.
- Spec, plan, tasks (as in [Spec Kit](https://github.com/github/spec-kit)): what and why, then how, then one-diff-sized steps.
- Golden set: fixed questions with checked answers, used to score every change.
- Execution accuracy: the agent's query result equals the gold result, not just similar-looking SQL.
- Receipt: every number in the answer text must appear in the query result.
- Consistency: how often repeated runs of one question give the same result.

## Getting started

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/krishnamohan-seelam/third-umpire.git
cd third-umpire
uv sync
uv run third-umpire hello
```

## Running tests

Tests use [pytest](https://docs.pytest.org/) and live in `tests/`. `uv sync` installs pytest as a dev dependency.

```bash
uv run pytest
```

## Project layout

```text
src/third_umpire/   package source (entry point: third_umpire:main)
tests/              pytest tests
pyproject.toml      project metadata and build config (uv_build)
.python-version     pinned Python version
```

Planned as the workflow grows: `CLAUDE.md` (instruction file), a constitution, `docs/adr/` (decision records), `specs/` (spec, plan, tasks) and a golden set with an evaluation runner.

## Status

Early scaffold. No agent logic yet.
