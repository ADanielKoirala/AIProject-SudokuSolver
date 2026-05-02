"""
Simple benchmark for the MRV-based Sudoku solver.

Run:
    python src/benchmark.py
"""

from __future__ import annotations

import time
from sudoku_solver import Board, SudokuSolver

PUZZLES: list[Board] = [
    [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9],
    ],
    [
        [0, 0, 0, 2, 6, 0, 7, 0, 1],
        [6, 8, 0, 0, 7, 0, 0, 9, 0],
        [1, 9, 0, 0, 0, 4, 5, 0, 0],
        [8, 2, 0, 1, 0, 0, 0, 4, 0],
        [0, 0, 4, 6, 0, 2, 9, 0, 0],
        [0, 5, 0, 0, 0, 3, 0, 2, 8],
        [0, 0, 9, 3, 0, 0, 0, 7, 4],
        [0, 4, 0, 0, 5, 0, 0, 3, 6],
        [7, 0, 3, 0, 1, 8, 0, 0, 0],
    ],
]


def main() -> None:
    print("Puzzle | Solved | Time (ms) | Nodes explored")
    print("------ | ------ | --------- | --------------")

    for index, puzzle in enumerate(PUZZLES, start=1):
        solver = SudokuSolver(puzzle)
        start = time.perf_counter()
        solved = solver.solve()
        elapsed_ms = (time.perf_counter() - start) * 1000
        print(f"{index:>6} | {str(solved):>6} | {elapsed_ms:>9.3f} | {solver.nodes_explored:>14}")


if __name__ == "__main__":
    main()
