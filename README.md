# Third Umpire

## Goal

A cricket stats analyst agent, built with the help of AI agents. The main theme of this project is to demonstrate how to apply AI engineering practices (think, design, spec, code, review, evaluate) and how to get reliable, repeatable output from them.

## Concepts

- Agentic loop: the agent gathers context, plans, edits, runs tools and checks results, repeating until done.
- Instruction file (CLAUDE.md / AGENTS.md): short, versioned project rules the agent reads every session.
- Constitution: a few testable principles every spec and task must respect.
- ADR: one-page decision record: context, decision, consequences. Never deleted, only superseded.
- Spec, plan, tasks: what and why, then how, then one-diff-sized steps.
- Golden set: fixed questions with checked answers, used to score every change.
- Execution accuracy: the agent's query result equals the gold result, not just similar-looking SQL.
- Receipt: every number in the answer text must appear in the query result.
- Consistency: how often repeated runs of one question give the same result.