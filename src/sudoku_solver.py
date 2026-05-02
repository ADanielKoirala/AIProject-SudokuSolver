"""
AI Sudoku Solver

A clean, portfolio-ready Sudoku solver using constraint satisfaction concepts:
- Backtracking search
- Minimum Remaining Values (MRV) heuristic
- Constraint validation for rows, columns, and 3x3 subgrids

Run:
    python src/sudoku_solver.py
"""

from __future__ import annotations

from copy import deepcopy
from typing import List, Optional, Tuple

Board = List[List[int]]
Cell = Tuple[int, int]


EXAMPLE_PUZZLE: Board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]


class SudokuSolver:
    """Solves standard 9x9 Sudoku puzzles using CSP-style backtracking."""

    def __init__(self, board: Board):
        self.board = deepcopy(board)
        self.nodes_explored = 0

    def solve(self) -> bool:
        """Solve the puzzle in place. Returns True if a solution is found."""
        empty_cell = self._select_unassigned_cell()
        if empty_cell is None:
            return True

        row, col = empty_cell
        for value in self._candidate_values(row, col):
            if self._is_safe(row, col, value):
                self.board[row][col] = value
                self.nodes_explored += 1

                if self.solve():
                    return True

                self.board[row][col] = 0

        return False

    def _select_unassigned_cell(self) -> Optional[Cell]:
        """
        Select the next empty cell using Minimum Remaining Values (MRV).
        MRV chooses the cell with the fewest legal values, reducing branching.
        """
        best_cell: Optional[Cell] = None
        fewest_candidates = 10

        for row in range(9):
            for col in range(9):
                if self.board[row][col] == 0:
                    candidate_count = len(self._candidate_values(row, col))
                    if candidate_count < fewest_candidates:
                        fewest_candidates = candidate_count
                        best_cell = (row, col)

        return best_cell

    def _candidate_values(self, row: int, col: int) -> List[int]:
        """Return legal values for a cell based on current constraints."""
        return [value for value in range(1, 10) if self._is_safe(row, col, value)]

    def _is_safe(self, row: int, col: int, value: int) -> bool:
        """Check whether value can be placed at board[row][col]."""
        if value in self.board[row]:
            return False

        if value in [self.board[r][col] for r in range(9)]:
            return False

        box_start_row = 3 * (row // 3)
        box_start_col = 3 * (col // 3)
        for r in range(box_start_row, box_start_row + 3):
            for c in range(box_start_col, box_start_col + 3):
                if self.board[r][c] == value:
                    return False

        return True


def print_board(board: Board) -> None:
    """Print a Sudoku board in a readable grid format."""
    for row_index, row in enumerate(board):
        if row_index % 3 == 0 and row_index != 0:
            print("------+-------+------")

        row_values = []
        for col_index, value in enumerate(row):
            if col_index % 3 == 0 and col_index != 0:
                row_values.append("|")
            row_values.append(str(value) if value != 0 else ".")

        print(" ".join(row_values))


def main() -> None:
    print("Original puzzle:\n")
    print_board(EXAMPLE_PUZZLE)

    solver = SudokuSolver(EXAMPLE_PUZZLE)
    solved = solver.solve()

    if solved:
        print("\nSolved puzzle:\n")
        print_board(solver.board)
        print(f"\nNodes explored: {solver.nodes_explored}")
    else:
        print("No solution found.")


if __name__ == "__main__":
    main()
