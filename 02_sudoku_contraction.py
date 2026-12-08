#!/usr/bin/env python3
"""Compare dense enumeration and sparse incremental filtering on 4x4 Sudoku.

This is a transparent operation-count experiment, not a general Sudoku
benchmark. Rows are permutations of 1..4; validity requires each column and
2x2 box to contain four distinct values.
"""
from itertools import permutations

N = 4
SYMBOLS = tuple(range(1, N + 1))
ROWS = tuple(permutations(SYMBOLS))


def valid_completed_grid(grid):
    for c in range(N):
        if len({grid[r][c] for r in range(N)}) != N:
            return False
    for r0 in (0, 2):
        for c0 in (0, 2):
            box = [grid[r][c] for r in range(r0, r0 + 2)
                   for c in range(c0, c0 + 2)]
            if len(set(box)) != N:
                return False
    return True


def dense_enumeration():
    checked = 0
    solutions = []
    for a in ROWS:
        for b in ROWS:
            for c in ROWS:
                for d in ROWS:
                    checked += 1
                    grid = (a, b, c, d)
                    if valid_completed_grid(grid):
                        solutions.append(grid)
    return checked, solutions


def compatible_with_prefix(candidate, prefix):
    row_index = len(prefix)
    # Every column must remain duplicate-free.
    for col in range(N):
        seen = {row[col] for row in prefix}
        if candidate[col] in seen:
            return False
    # A 2x2 box is complete after every second row; check then.
    if row_index % 2 == 1:
        previous = prefix[-1]
        for c0 in (0, 2):
            box_values = (previous[c0], previous[c0 + 1],
                          candidate[c0], candidate[c0 + 1])
            if len(set(box_values)) != N:
                return False
    return True


def sparse_search():
    nodes_by_depth = [0] * (N + 1)
    solutions = []

    def visit(prefix):
        depth = len(prefix)
        nodes_by_depth[depth] += 1
        if depth == N:
            solutions.append(tuple(prefix))
            return
        for row in ROWS:
            if compatible_with_prefix(row, prefix):
                visit(prefix + [row])

    visit([])
    return nodes_by_depth, solutions


def main():
    dense_checks, dense_solutions = dense_enumeration()
    sparse_nodes, sparse_solutions = sparse_search()
    assert set(dense_solutions) == set(sparse_solutions)
    assert len(dense_solutions) == 288
    print("4x4 Sudoku row-permutation contraction")
    print(f"Possible row permutations: {len(ROWS)}")
    print(f"Dense complete grids checked: {dense_checks:,}")
    print("Sparse surviving prefixes by depth:", sparse_nodes)
    print(f"Dense solutions: {len(dense_solutions)}")
    print(f"Sparse solutions: {len(sparse_solutions)}")
    print("Solution-set agreement: PASS")
    print("Note: prefix counts are algorithm-specific operation counts, not runtimes.")


if __name__ == "__main__":
    main()
