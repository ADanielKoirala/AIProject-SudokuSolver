# AI Sudoku Solver

AI Sudoku Solver is a Python project that solves Sudoku puzzles using constraint satisfaction and search-based artificial intelligence techniques. The project began as an exploration of genetic algorithms and hill climbing, then was refactored into a cleaner solver using backtracking and the Minimum Remaining Values (MRV) heuristic.

## GitHub Description

AI-based Sudoku solver using constraint satisfaction, backtracking, and heuristic optimization to solve puzzles efficiently. Includes experimental genetic algorithm approaches, benchmark reporting, and clear documentation of algorithmic design decisions.

## Features

- Solves standard 9x9 Sudoku puzzles
- Uses backtracking search with constraint validation
- Applies the Minimum Remaining Values heuristic to reduce unnecessary search
- Tracks nodes explored during solving
- Includes a benchmark script for comparing solve time and search effort
- Preserves earlier genetic algorithm and hill-climbing experiments in the `experiments/` folder

## Tech Stack

- Python
- NumPy
- Constraint Satisfaction Problem (CSP) techniques
- Backtracking search
- Heuristic optimization

## Project Structure

```text
AIProject-main/
├── src/
│   ├── sudoku_solver.py      # Clean MRV-based Sudoku solver
│   └── benchmark.py          # Runtime and node-count benchmark
├── experiments/              # Original genetic algorithm / hill-climbing experiments
├── docs/
│   ├── RESUME_BULLETS.md
│   ├── SECOND_PROJECT_IDEAS.md
│   └── UPGRADE_PLAN.md
├── requirements.txt
├── .gitignore
└── README.md
```

## How It Works

Sudoku can be modeled as a Constraint Satisfaction Problem where each empty cell must be assigned a number from 1 to 9 while satisfying row, column, and 3x3 subgrid constraints.

This solver uses:

1. **Backtracking search** to try valid values recursively.
2. **Constraint checking** to reject values that violate Sudoku rules.
3. **Minimum Remaining Values (MRV)** to choose the next empty cell with the fewest legal options.

MRV improves the basic backtracking approach by reducing the number of unnecessary branches explored during search.

## How to Run

Clone the repository and install dependencies:

```bash
pip install -r requirements.txt
```

Run the solver:

```bash
python src/sudoku_solver.py
```

Run benchmarks:

```bash
python src/benchmark.py
```

## Example Output

```text
Original puzzle:

5 3 . | . 7 . | . . .
6 . . | 1 9 5 | . . .
. 9 8 | . . . | . 6 .
------+-------+------
8 . . | . 6 . | . . 3
4 . . | 8 . 3 | . . 1
7 . . | . 2 . | . . 6
------+-------+------
. 6 . | . . . | 2 8 .
. . . | 4 1 9 | . . 5
. . . | . 8 . | . 7 9

Solved puzzle:

5 3 4 | 6 7 8 | 9 1 2
6 7 2 | 1 9 5 | 3 4 8
1 9 8 | 3 4 2 | 5 6 7
```

## Design Decisions

- Used Python for fast experimentation and clear algorithm implementation.
- Preserved the original genetic algorithm versions in `experiments/` to show iteration and learning.
- Refactored the main solver into `src/` so employers can quickly identify the production-quality version.
- Added benchmark reporting because performance measurement is more impressive than simply saying the algorithm is efficient.

## Future Improvements

- Add automated unit tests with `pytest`
- Add a puzzle generator with difficulty levels
- Compare basic backtracking, MRV backtracking, genetic algorithm, and hill climbing
- Build a small web interface using Flask/Django + React
- Add GitHub Actions for automated testing

