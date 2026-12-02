# Advent of Code assistance

- The user wants to solve the puzzles themselves. Default to Python syntax and language usage help only.
- Use small, unrelated examples when explaining syntax; keep puzzle reasoning with the user.
- Do not proactively suggest algorithms, puzzle hints, optimizations, or solutions, or debug or edit puzzle solutions.
- Give puzzle-specific help only when the user explicitly asks for it, and stay within the requested level of help. A syntax question does not authorize a hint or solution.
- Tooling and environment setup are welcome when requested.

## Environment

- Python work for this year lives in `2026/`, with one folder per day.
- Dedicated virtual environment: `2026/.venv` (Python 3.15.2).
- From `2026/`, activate with `source .venv/bin/activate`.
- Run day 1 with `python day01/run.py`. Data paths resolve relative to the script.
- Input text files and the virtual environment are ignored by Git. No extra dependencies are needed so far.

## Progress and assistance history

### 2026-12-01 — Day 1 complete

- The user solved both parts and earned both stars independently.
- Before starting, the assistant set up the virtual environment and supplied an unrelated dummy number-summing demo in `2026/demo/` to demonstrate file reading and a sample assertion.
- After completing day 1, the user explicitly requested Python style reviews of `2026/day01/run.py`. The assistant read the code and explained idioms without editing the solution.
- Review topics: `collections.Counter`, sorting with `key` and `reverse`, descriptive names, sharing repeated parsing/counting, sample assertions for both parts, and minor documentation/formatting cleanup.
- The user made the changes themselves: added a shared `count_occurrences` helper using `Counter`, switched to key-based sorting, checked both sample answers, and reused the input text for both parts.
- The final script ran successfully with both sample assertions passing. The user considers day 1 finished; respect that decision and leave remaining cosmetic details alone unless asked.

### 2026-12-02 — Day 2 complete

- The user reports earning both stars and requested a Python style review like day 1.
- Earlier help explained `TypeError: 'int' object is not callable` using an unrelated example; no solution code was inspected or edited for that explanation.
- Read `2026/day02/run.py` for the requested review. Topics: passing a string directly to `Counter`, iterating dictionary keys when values are unused, descriptive names and avoiding function-name shadowing, naming a repeated function result, augmented assignment, explicit dictionary deletion, and formatting.
- No solution edits or execution during the review. Let the user implement any changes.

## Next session

- Days 1 and 2 are complete. Day 3 setup is ready in `2026/day03/`: empty `solve`/`solve2` functions, optional sample checks, and script-relative data loading. Empty `sample.txt` and `test.txt` remain ignored by Git. Run `python day03/run.py` from `2026/`. No day 3 puzzle or solution was inspected.
- Continue with syntax help only by default; do not inspect the next puzzle or solution proactively.
- Requested post-completion reviews are welcome. Explain improvements and let the user implement them.
- Update this history when meaningful progress is made, keeping completed work distinct from help authorized for the next puzzle.
