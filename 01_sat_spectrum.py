#!/usr/bin/env python3
"""Small exhaustive SAT example of clause-violation factorisation.

A clause contributes a rank-one outer product across a two-way variable
partition. The script verifies that summing those products reproduces the
full violation matrix exactly. This is a representation result, not a SAT
solver or a polynomial-time algorithm.
"""
from itertools import product
import numpy as np

# Literals are signed, 1-based variable indices. Positive means x_i; negative
# means NOT x_i. This small formula has exactly one satisfying assignment.
N_VARS = 4
CLAUSES = [
    (1, 2), (-1, 2), (1, -2),       # force x1 = x2 = True
    (3, 4), (-3, 4), (3, -4),       # force x3 = x4 = True
]


def assignments(indices):
    return list(product((0, 1), repeat=len(indices)))


def literal_is_false(literal, values, index_map):
    value = values[index_map[abs(literal)]]
    return value == 0 if literal > 0 else value == 1


def clause_false_on_block(clause, block, block_values):
    index_map = {var: i for i, var in enumerate(block)}
    relevant = [lit for lit in clause if abs(lit) in index_map]
    # A clause with no literals in this block imposes no local restriction.
    return int(all(literal_is_false(lit, block_values, index_map) for lit in relevant))


def build_violation_matrix(n_vars, clauses, left_vars):
    right_vars = [v for v in range(1, n_vars + 1) if v not in left_vars]
    left = assignments(left_vars)
    right = assignments(right_vars)
    matrix = np.zeros((len(left), len(right)), dtype=np.int64)
    for clause in clauses:
        a = np.array([clause_false_on_block(clause, left_vars, x) for x in left])
        b = np.array([clause_false_on_block(clause, right_vars, y) for y in right])
        matrix += np.outer(a, b)
    return matrix, left, right, right_vars


def main():
    left_vars = [1, 2]
    matrix, left, right, right_vars = build_violation_matrix(N_VARS, CLAUSES, left_vars)
    # Direct evaluation is an independent check of the factorised construction.
    direct = np.zeros_like(matrix)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            full = {**dict(zip(left_vars, x)), **dict(zip(right_vars, y))}
            direct[i, j] = sum(
                int(all((full[abs(lit)] == 0 if lit > 0 else full[abs(lit)] == 1)
                        for lit in clause))
                for clause in CLAUSES
            )
    assert np.array_equal(matrix, direct)
    rank = int(np.linalg.matrix_rank(matrix.astype(float)))
    satisfying = int(np.count_nonzero(matrix == 0))
    print("Two-block clause-violation factorisation")
    print(f"Variables: {N_VARS}; clauses: {len(CLAUSES)}")
    print(f"Partition: {left_vars} | {right_vars}")
    print(f"Violation matrix shape: {matrix.shape}")
    print(f"Real-valued matrix rank: {rank}")
    print(f"Zero-violation assignments: {satisfying}")
    print("Exact factorisation check: PASS")
    print("Caution: the assignment matrix is exponentially sized in the block sizes.")


if __name__ == "__main__":
    main()
