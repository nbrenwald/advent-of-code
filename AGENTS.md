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
- After completion, the user shared the description and discussed the approaches: `solve2` explores concrete instruction strings breadth-first; `solve3` tests candidate periods for consistency, avoiding wildcard assignments. The user clarified they learned the faster approach from forum discussions and wrote the implementation themselves. Do not describe the approach as independently discovered.
- Day 4 code and notes were committed as `097b954` and pushed to `origin/main`. Subsequent discussion and a bounded reproduction of the old search explained exponential branching, queue memory, feasibility versus construction, and direct modulo-based checks. No solution changes were made for the discussion.

### 2026-12-05 — Day 5 complete

- The user reports completing day 5 and making two attempts at part 2. They requested the usual read-only Python review; wait for the description before discussing algorithmic alternatives.
- Read `2026/day05/run.py` without editing or executing it. Flagged inactive part 1's mismatched evaluator call and `set.add` arguments; sample assertions are commented out.
- Style review topics: duplicated instruction evaluators, shorter slicing syntax, descriptive names for instruction sequences and caches, direct iteration over `product`, and named numeric limits.
- Do not run abandoned part 2 attempts as routine review. Let the user implement any changes and request follow-up checks.
- Follow-up: part 1's call is fixed and both sample checks are enabled. Sample-only verification passes: `solve` = 4268 and `solve3` = 35332647. The user intentionally kept `solve2` to show the first approach for the later discussion; leave it and its supporting code in place until that discussion. No solution edits or personal-input execution during review.
- The user then supplied the day 5 description. Discussed part 2 as finite-state graph reachability: display values 0–9999 are states, buttons are transitions. `solve2` caches histories, while `solve3` avoids extending histories whose resulting value was already explored. Future behavior depends only on the current display, so equivalent histories can be merged. A further improvement would queue values from initial state 0 and apply one button at a time; current `solve3` still stores and replays histories. No solution changes made for discussion.
- After that discussion, the user implemented `solve4`, queuing display values and applying individual buttons. Review caught an exclusive upper bound that omitted 9999; the user fixed it and switched the main sample check to `solve4`. Verification passes: part 1 sample 4268, part 2 sample 35332647, and the `[9]` four-digit boundary case 11106. The assistant made no solution edits. The user considers day 5 complete; leave remaining cosmetic details alone unless asked.

### 2026-12-07 — Day 6 complete

- The user reports completing day 6; part 2 was hard. They have little time for cleanup and requested a brief read-only Python review.
- Read `2026/day06/run.py` without editing or executing it. Keep feedback limited: part 2 sample assertion references an unassigned variable if enabled; unpack queued tuples for readability; group repeated reference-coordinate data for later cleanup.
- The user then supplied the completed puzzle description for discussion. Explained part 1 as BFS shortest distances from four degree-two corners; part 2 as grid reconstruction using boundary traversal then multi-source BFS. Four choices of origin corner and two adjacent directions cover eight rotations/reflections; equal reference-point translation deltas identify the correct placement. Discussed adjacent-corner distance reconstruction as an alternative. Both approaches take O(V + E) time and O(V) auxiliary space, or O(V) time for a square grid. No execution or solution edits; no cleanup expected today.

- On request to commit/push and move on, verified the part 1 sample returns 6. Part 2 remains tied to personal reference coordinates and was not executed. Solution committed as written; input text files remain ignored. Day 7 preparation is authorized; syntax help only by default.

### 2026-12-07 — Day 7 complete with part 2 assistance

- User solved part 1 independently. For part 2 they tried forward coordinate resolution and plotting known points, then copied a Gauss–Jordan elimination implementation from the internet after advice about equations/Z3.
- They supplied the statement and requested help understanding the copied implementation, then explicitly authorized inspecting test data and building a Z3 solution together.
- Input has 797 instructions, including multiple constraints for 183 location names. Forward dependency evaluation resolves 247 locations but not X. Combining simultaneous constraints supports deductions that forward evaluation misses.
- User replaced copied solve3 with a Z3 implementation, entering each step themselves with assistant guidance: a dictionary of symbolic Real coordinate pairs, fixed-position/offset/midpoint equations, solver.check(), and model.eval() for X. Z3 5.4.1 is installed in 2026/.venv. Distinguish independently solved part 1 from assisted part 2; no assistant solution edits.
- User reports the Z3 version worked for part 2 and requested a commit, then day 8 preparation. Part 1 sample independently verified as (10185.0, 13797.0). Part 2 personal input was not executed by the assistant; target uniqueness was not checked. Leave further cleanup unless requested.

### 2026-12-08 — Day 8 complete independently

- User reports solving both parts independently and supplied the statement for approach discussion. Part 2 involved running `solve2` to track positions, manually identifying the required earlier substring, and putting those indexes into `solve4`.
- Read `2026/day08/run.py` for discussion; no solution edits, execution, or input inspection. Part 1 directly simulates string extension. Part 2 tracks lengths/copy ranges then materializes an earlier prefix and extracts a reversed slice using hardcoded indexes.
- Discussed separating position tracking from character construction and automating the manual mapping through reversed copy blocks. Implementation remains user-led; no rewrite requested. `solve3`/`solve4` print rather than return their result and part 2 sample verification is disabled; no independent correctness verification performed.

## Improvements to revisit after the event

- The user wants to work through improvements together at the end, with explanations and user-led implementation. Keep these as deferred exercises; do not rewrite completed solutions now or start automatically.
- **Day 3: construct squares from two adjacent corners.** Iterate unordered tree pairs with `itertools.combinations(trees, 2)`. For a side displacement `(dr, dc)`, use perpendicular displacements `(dc, -dr)` and `(-dc, dr)` to find the other two corners on either side. Test membership in the tree set.
- Work through duplicate counting: checking every unordered pair in both directions finds each square four times, so divide matches by four, or deduplicate with `tuple(sorted((a, b, c, d)))` in a set. Compare readability, storage, and O(T^2) pair-search time with the original approach, where T is the tree count.
- The day 3 description and these ideas have already been discussed. Revisit and implement them collaboratively when the user asks at the end of the event.
- **Day 4: check candidate periods directly with modulo.** The user explicitly wants to try this together after the event. For proposed instruction length `k`, group barcode positions using `index % k`, ignore `?`, and reject conflicting known colors in any group. Compare this with the existing chunk-and-column implementation; reuse the period-checking helper for both parts if desired. Explain the steps and let the user implement them. Do not start this refactor now.

- **Day 7: reproduce the Z3 solution after day 12.** The user plans to return and rebuild it themselves to check understanding. Keep this as a user-led exercise; do not start automatically or supply the full solution upfront.
- **Day 8: automate manual position mapping.** The user is satisfied with the independently completed solution as written and wants to revisit it later. Work through replacing manually calculated copy indexes with backwards position mapping collaboratively when requested; leave the code and debug output alone now.

- **Day 10: learn A* together.** User explicitly wants to revisit this with the other deferred improvements after the event. Compare joint-state BFS with A*, explain priority queues and admissible heuristics (such as maximum individual remaining shortest distance), and let the user implement the changes step by step. Do not start automatically or supply a full rewrite.

### 2026-12-11 — Day 9 deferred; day 10 prepared

- User found day 9 too tricky and wants to return to it later. Leave its work untouched; no inspection or assistance requested.
- Created day 10 scaffold with empty solvers, optional sample checks, and ignored sample.txt/test.txt. No puzzle or input inspected; syntax help only by default.

### 2026-12-12 — Day 10 complete

- User reports earning both stars and requested a read-only review focused on major Python idioms and structure, without small cosmetic feedback.
- Read `2026/day10/run.py` only; no solution edits, execution, or puzzle/input inspection.
- Review priorities: immutable tuples as visited-state keys instead of string conversions, data-driven direction loops to consolidate repeated movement handling, shared map parsing, and a set for membership-only visited tracking in `bfs`.
- Let the user implement any changes and request follow-up review. Algorithm discussion remains deferred until explicitly requested; day 9 remains deferred.
- Tuple follow-up: user fixed all four membership checks to use `tuple(...)`, matching visited additions. Read-only verification confirms consistent keys; queue entries and shelter comparisons remain lists. No solution edits or execution.
- Direction-loop follow-up: user consolidated bfs2 movement blocks. Loop/comprehension/queue structure is correct; flagged inclusive row upper bound and checking the current cell instead of destination. Advised destination-row width for the column bound. No solution edits or execution.
- Follow-up inspection confirms strict row bound and destination wall check fixed. Column width still uses current row, which is correct for a rectangular grid; did not inspect input to verify shape. Refactor otherwise matches prior movement logic. User confirms it runs; no assistant execution or solution edits.

- User supplied the completed day 10 statement for approach discussion. Explained part 1 as individual BFS shortest paths summed per region (valid with independent robot areas/distinct reachable shelters), and part 2 as BFS on the product graph of joint robot positions, with four broadcast transitions per state. Visited-state merging is valid because future moves depend only on current positions. Discussed DFS, greedy independent routing, and A* tradeoffs; no implementation changes requested.
- Complexity discussion: for R robots with p_i reachable positions, at most product(p_i) joint states; each transition costs O(R), giving O(R * product(p_i)) time/space upper bounds for current representation. Current goal-list equality assumes robot and shelter ordering correspond; valid for separate areas in corresponding scan order, not a general interchangeable-shelter test. Personal input not inspected or executed. Day 11 text was pasted accidentally; user explicitly asked to ignore it.

- Day 10 performance discussion requested: suggested precomputing each walkable cell's destination for each direction (including blocked self-moves), tuple states throughout to avoid duplicate conversions, and optional integer cell IDs to reduce nested tuple allocation/hashing. These preserve BFS and do not reduce its worst-case joint state count. No profiling, execution, input inspection or solution edits; no measured speedup claimed. User-led implementation.

- Day 10 movement precomputation follow-up: read user implementation; nested position/direction lookup correctly preserves movement and blocked self-moves for rectangular grids. BFS uses lookup instead of repeating checks. Suggested directly reusing position and direction tuple keys to avoid reconstructing them in the hot loop. No execution, benchmarks or solution edits.

- Day 10 precomputation IndexError: user traceback and saved code show column bound uses current row width before indexing destination row. Explained changing len(arr[i]) to len(arr[i + d[0]]) after row bounds check. Error indicates destination row is shorter; precomputing all cells can expose uneven boundaries that reachable-only traversal never touched. Input not inspected; no solution edits/execution.

- User confirms the movement-precomputation version works and requested another commit. Destination-row bounds are fixed; no assistant execution or solution edits. Input row widths were not independently checked.

### 2026-12-12 — Day 11 prepared

- User requested day 11 preparation after committing day 10 performance changes. Created empty solvers, optional sample assertions, and ignored sample.txt/test.txt. No day 11 solution or input inspected; previously pasted statement remains set aside. Syntax help only by default.

### 2026-12-14 — Day 11 complete with forum interval hint

- User reports both stars. Built a Z3 model using experience from day 7; it worked on the sample but enumerating the personal input's 144549295777798 solutions was impractical.
- A forum suggestion about intervals supplied the breakthrough. User implemented forward interval propagation with multiplicities and independently added aggregation after observing about 30 million intervals by instruction 70 of 180.
- Requested read-only Python and approach review. Discussed duplicate function names, parsing once per instruction, tuple unpacking, and grouping ranges by endpoints rather than including multiplicity in dictionary keys. User implemented the endpoint-key change and reports runtime under one second; no assistant benchmark.
- Both samples independently verified after the change: part 1 = 3545, part 2 = 40. No personal-input execution or assistant solution edits. Finite starting range remains an unproven bound; discussed infinite endpoints, but user chose to leave this as written. Respect completion and leave further cleanup unless requested.
- User requested committing day 11 and notes. Day 9 remains deferred; no day 12 preparation or inspection requested.

## Next session

- 2026-12-18 handoff: User requested committing/pushing day 9 and moving to day 12, the last day. Day 9 final samples independently pass: part 1 = 1853455, part 2 = 2663193; no final personal-input rerun. User measured maximum search depth 443 and may try recursion later, but no rewrite requested. Day 12 now has empty solvers, optional sample assertions, and ignored empty sample.txt/test.txt; scaffold smoke check passes. No day 12 statement or input inspected; syntax help only by default. Day 9 solution and retained experiments are preserved as written. Root .gitignore now ignores __pycache__/. Existing unrelated 2025/day01/part1.py edit is left separate. Deferred end-of-event exercises remain user-led and do not start automatically.

- 2026-12-18: **Day 9 is complete with part 2 assistance.** User independently solved part 1, implemented all solution changes themselves, and now reports two gold stars and about 30 seconds for part 2. Final `solve2` uses constraint propagation, board-loop rejection, and iterative backtracking choosing an unresolved tile with minimum legal shapes; `solve2old` preserves the path-following version. Assistant supplied high-level hints, code reviews, bounded profiling and controlled smaller-case comparisons, but made no solution edits. Per-candidate loop checks in `prefill` are disabled with `None`; they did not reduce state counts in the controlled completed cases. Read final code for requested post-completion review only; no final-version execution or personal-input rerun. Review points: `min(..., key=...)` for tile selection, redundant search `visited`, initial-board failure/solved handling before indexing an empty candidate mapping, and row-count bound in `is_possible2`. Respect completion; no automatic cleanup, more profiling, day 12 preparation, or next-puzzle inspection.

- Day 9 requested correctness review after zero-option pruning and first 2x2 loop check: read updated code only; no execution or solution edits. User explicitly knows larger loops are not detected yet. Snapshot/CLEAN structure and worth_exploring guard look consistent. Flagged completion at total trace count minus one, before testing worth_exploring, with no explicit final closure validation; loop scan starts at 1 and misses top/left boundary blocks. Printing whole boards on loop rejection can add substantial overhead, unmeasured. Keep corrections user-led; no claim solver is otherwise proven correct or will finish quickly.

- Day 9 hint follow-up: user added board snapshots and reruns `prefill` at each path step; reports no answer after ten minutes. Read updated `prefill`/`solve2` only, no execution or edits. Next small nudge: `prefill` acts on exactly one possible shape, but should consider what zero possibilities means for a tentative branch. Whole-board copying/scanning also adds per-step cost; no measured bottleneck or speedup claimed. Stay at very high-level hints.

- 2026-12-17: Day 9 resumed. User independently completed part 1 and reports recursive/iterative part 2 backtracking works on examples but hits recursion depth or runs too slowly on personal input. Supplied full statement and explicitly authorized reading code and test data for very high-level hints only. Read day09/run.py and test.txt; no execution or solution edits. First nudge: reuse part 1 deductions after tentative choices, rather than only before search. No full algorithm, rewrite, or answer supplied; part 2 remains incomplete.

- Day 10 is complete; movement precomputation committed and A* saved as a deferred user-led exercise. Day 9 remains deferred. Day 11 is complete with a forum interval hint and user-implemented aggregation; both samples pass. No next-day work requested. Syntax help only by default.

- Days 1–8 are complete; day 7 part 2 was completed with assistance, day 8 independently. Day 6 was pushed as `1f4c573`.
- Day 6 is complete according to the user. A brief read-only style review was requested and given; no execution or solution edits. The user has little time for fixes. The puzzle description and approach discussion are complete. No further cleanup or next-day inspection unless requested.
- Day 7 uses the user-entered Z3 solve3 built with assistant guidance. Committed as `dccbd7a`; no push requested. The user plans to reproduce it after day 12.
- Day 8 statement and solution read for post-completion approach discussion. Part 2 uses manual position calculations with `solve2` and hardcoded extraction in `solve4`. The user wants to leave it as written and revisit later. Part 1 sample verified as `dceacbed`; no part 2 or personal-input execution. User requested committing day 8 and preparing day 9; no push requested.
- Day 9 scaffold is ready in `2026/day09/`: empty solvers, optional sample checks, and ignored sample.txt/test.txt. Run `python day09/run.py` from `2026/`. No day 9 puzzle inspected; syntax help only by default.
- Day 3's two-corner alternative and day 4's modulo period checks are saved above as deferred improvement exercises for after the event.
- Continue with syntax help only by default; do not inspect the next puzzle or solution proactively.
- Requested post-completion reviews are welcome. Explain improvements and let the user implement them.
- Update this history when meaningful progress is made, keeping completed work distinct from help authorized for the next puzzle.
