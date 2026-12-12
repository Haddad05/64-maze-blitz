# 64-Maze Blitz — Fastest Python Solver

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Haddad05/64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Haddad05/64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the [64-Maze Blitz bounty](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) on make.fun: given a batch of up to 64 mazes, find the fewest 4-way steps from `S` to `E` in each, or `-1` if unreachable — in under 0.75 seconds per hidden test, Python startup included.

## How it works

`main.py` is a single-file, standard-library-only exact BFS solver:

- **File in, file out — never stdin/stdout.** It reads the one batch file in `/input/<id>.in` and writes answers to `/output/<id>.out`. (The listing's sample check that pipes stdin/stdout is a trap: in grading stdin is closed and stdout is not read.)
- **Flat grid padded with walls.** Each maze is copied into a `bytearray` one cell wider on every side, so the hot loop needs no bounds checks.
- **Visited marking by mutation.** A visited cell is overwritten with `#` in the grid itself, so each neighbour costs exactly one bytearray lookup — no distance array, no set/dict, no per-cell distance lookup.
- **Layer-by-layer BFS.** The distance is the layer counter; `E` is recognised once per popped cell instead of once per neighbour.
- **Unrolled neighbours, byte-level parsing.** The whole input file is read at once and split on newlines; `S`/`E` are located with C-speed `bytes.find`.

## Running it

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

Python 3.13, standard library only, no network. One run handles one test batch.

## Local benchmarks

Wall time including Python startup, Python 3.12.3 on this machine, median of 5–7 runs. The practice test is the kit's `p1-practice.in` (40 mazes, ~212,000 cells); the synthetic batches are generated locally (up to 244,800 cells, near the 250,000-cell hidden-test cap).

| Test | v1 | v2 (this entry) |
|---|---|---|
| Practice test (kit) | ~77 ms | ~60 ms |
| 17× open 120×120 (244,800 cells) | 129.5 ms | 94.7 ms |
| 17× random walls 120×120 | 103.8 ms | 70.9 ms |
| 8× serpentine 120×120 (paths ~14k steps) | 55.2 ms | 56.2 ms |
| 8× perfect mazes 119×119 | 47.8 ms | 42.1 ms |
| 64× small random mazes | 40.7 ms | 34.8 ms |
| 10× unreachable / open 120×120 | — | 48.1 ms |

Correctness: all 3 kit examples byte-identical to the reference outputs, plus 6 hand-made edge cases (adjacent `S`/`E`, 2×2 unreachable, 2×120 and 120×2 corridors, boxed-in `S`) and all synthetic batches verified against an independent reference BFS — 0 failures.

## Files

- `main.py` — the solver (the entry)
- `STRATEGY.md` — approach, the v1 → v2 revision, and what was tried and rejected
- `LICENSE` — MIT © 2026 NASRUL HADAD
