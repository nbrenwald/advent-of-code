# Advent of Code assistance

- The user wants to solve the puzzles themselves. Default to Python syntax and language usage help only.
- Use small, unrelated examples when explaining syntax; keep puzzle reasoning with the user.
- Do not proactively suggest algorithms, puzzle hints, optimizations, or solutions, or debug or edit puzzle solutions.
- Give puzzle-specific help only when the user explicitly asks for it, and stay within the requested level of help. A syntax question does not authorize a hint or solution.
- Tooling and environment setup are welcome when requested.

## Post-completion review routine

- The user solves each day themselves, then asks for a review after earning both stars. Wait for their request.
- Start with a read-only Python style and readability review: explain idioms, naming, and small improvements. The user implements solution changes and may request another look.
- When the user asks to discuss approaches or supplies the puzzle instructions for that purpose, name their algorithm, explain why it fits, and compare alternatives and tradeoffs without rewriting their solution.
- Explain runtime and space complexity in terms of input size, distinguishing auxiliary space from input storage and recognizing the fixed six-color alphabet where relevant to day 2.
- Discuss how an experienced programmer might simplify the representation or group repeated work when asked. Distinguish a prescribed greedy rule from a proven globally optimal strategy.
- Keep reviews conversational and educational. Respect completion; leave cosmetic details alone once the user is satisfied. Completion of one day does not authorize hints or inspection for the next.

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
- After the review, the user shared the puzzle instructions and explicitly requested discussion of alternatives. Discussed simulation, a directed cycle, frequency counting with greedy selection, exhaustive permutation search, modular distances, and processing equal-color groups. Both implementations take O(n) time and O(1) auxiliary space for the fixed alphabet; input storage is O(n). No solution changes were made for this discussion.

### 2026-12-04 — Day 3 complete

- The user reports finishing day 3 and requested the established read-only Python style review.
- Read `2026/day03/run.py` and gave iterative style reviews without editing the solution. Puzzle instructions were not provided or inspected; algorithmic alternatives were not assessed.
- Review priorities: separate debug rendering from calculation, extract repeated corner calculations and shared parsing, use `enumerate` and descriptive coordinate names/unpacking, restore known sample assertions, and remove unused code and formatting leftovers.
- Let the user implement changes and request follow-up reviews. Algorithm discussion remains available when explicitly requested.
- The user implemented `enumerate`, shared corner calculations, separated debug rendering, `for`/`range`, and `all` membership checks. Both sample checks pass (91 and 196); personal input was not run during review. The user considers the code ready to commit. Leave remaining cosmetic details alone unless asked.

### 2026-12-05 — Day 4 complete

- The user reports completing day 4. Their first part 2 attempt (`solve2`) did not finish in practical time; they switched to a much faster approach (`solve3`).
- Requested the usual read-only Python style review. Read `2026/day04/run.py` without editing or executing it. No puzzle description was supplied or inspected; defer algorithm comparison until the user shares it.
- Review topics: duplicate `split_lines_by_length` definition, implicit `None` return path in `find_minimum_instruction3`, restoring sample checks, descriptive names for alternate approaches, isolating debug prints, repeated appends, direct returns in wrapper functions, and removing redundant boolean state.
- Let the user implement changes and request follow-up reviews. Do not run the slow abandoned attempt as part of routine review.
- Follow-up: duplicate helper removed, fallback return added, wrappers simplified, indentation fixed, and both sample checks restored. Sample-only execution passes: `solve` = 31, `solve3` = 16. The user deliberately retained some debug output; respect that choice and do not keep asking them to remove it. No solution edits or personal-input execution during review.

## Improvements to revisit after the event

- The user wants to work through improvements together at the end, with explanations and user-led implementation. Keep these as deferred exercises; do not rewrite completed solutions now or start automatically.
- **Day 3: construct squares from two adjacent corners.** Iterate unordered tree pairs with `itertools.combinations(trees, 2)`. For a side displacement `(dr, dc)`, use perpendicular displacements `(dc, -dr)` and `(-dc, dr)` to find the other two corners on either side. Test membership in the tree set.
- Work through duplicate counting: checking every unordered pair in both directions finds each square four times, so divide matches by four, or deduplicate with `tuple(sorted((a, b, c, d)))` in a set. Compare readability, storage, and O(T^2) pair-search time with the original approach, where T is the tree count.
- The day 3 description and these ideas have already been discussed. Revisit and implement them collaboratively when the user asks at the end of the event.

## Next session

- Days 1–4 are complete. Day 4's first post-completion style review has been given; the user implements changes. Wait for the puzzle description before comparing `solve2` and `solve3` algorithmically. No day 5 setup or inspection has been requested.
- Day 3's two-corner alternative is saved above as a deferred improvement exercise for after the event.
- Continue with syntax help only by default; do not inspect the next puzzle or solution proactively.
- Requested post-completion reviews are welcome. Explain improvements and let the user implement them.
- Update this history when meaningful progress is made, keeping completed work distinct from help authorized for the next puzzle.
