---
name: "code-review-and-quality"
description: "Runs a multi-axis quality review before merge. Use after implementation and before considering work complete."
---

# Code Review and Quality

## Overview

Every non-trivial change should be reviewed across correctness, readability, architecture, security, and performance.

## Five-axis review

1. Correctness: does behavior match requirements and edge cases?
2. Readability: is intent clear and maintainable?
3. Architecture: are boundaries and abstractions appropriate?
4. Security: are inputs validated and risky paths handled safely?
5. Performance: any obvious regressions or expensive paths?

## Rules

- Fix critical issues before completion.
- Keep feedback actionable and specific.
- Prefer smaller, reviewable changes over large diffs.
- Approve when the change clearly improves code health, even if not perfect.

## Code layout

- Put every helper function in the package (`src/<package>/<module>.py`), not in a script or notebook.
- Name modules for what they do, so each function has a meaningful namespace, and give each function tests.
- Notebooks import and call the package.

## Documentation

- Write Markdown (README, docs, project card) with one sentence per line, so reviews and diffs point at single sentences.

## Portable paths

Code must not contain local paths that only work on one machine. Every path is relative to the project, or comes from an argument, config, or environment variable.

- Reject absolute paths to a home directory (`/Users/<name>`, `/home/<name>`, `C:\Users\<name>`, `~/`), mounted volumes (`/Volumes/`), and fixed temp paths (`/tmp/`).
- Find project files from the code: use `Path(__file__)` or `importlib.resources`. In tests, use `tmp_path` and paths relative to the test file.
- Check code, tests, docs, notebooks, configs, and committed outputs. Do not paste local paths from tool output or logs into any of them.
- Scan tracked files before you finish. Any match needs a fix or a written reason.

## Quality gates

- Tests pass for changed behavior.
- Lint/type checks pass.
- No known high-severity defects remain.
- No local absolute paths remain in tracked files.

## Suggested commands

- `uv run --frozen pytest`
- `pre-commit run --all-files`
- `git grep -n -I -E '(/Users/|/home/|/Volumes/|[A-Za-z]:\\+Users\\|~/|/tmp/)' -- . ':!uv.lock' ':!.agents'`
