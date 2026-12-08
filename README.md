# Tensor Constraint Research

Reproducible exploratory experiments on SAT clause factorizations, tensor-style constraint contraction, Sudoku enumeration, and diffusion in a toy substitution-permutation network (SPN).

> **Research status:** exploratory and educational. These scripts demonstrate small finite examples and operation counts. They do not prove a complexity separation, solve P vs NP, or establish cryptographic security.

## Experiments

| File | Purpose | Main check |
|---|---|---|
| `01_sat_spectrum.py` | Builds a two-block clause-violation matrix as a sum of rank-one outer products. | Factorised matrix equals direct clause evaluation. |
| `02_sudoku_contraction.py` | Compares dense 4×4 Sudoku enumeration with sparse incremental prefix filtering. | Both methods return the same 288 grids. |
| `03_spn_diffusion_benchmark.py` | Measures how one-bit input changes spread through a toy SPN using alternative diffusion layers. | Reports average output-bit Hamming distance by round. |

## Requirements

- Python 3.10 or later
- NumPy 1.24 or later (only required by the SAT matrix experiment)

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Run each experiment:

```bash
python 01_sat_spectrum.py
python 02_sudoku_contraction.py
python 03_spn_diffusion_benchmark.py
```

## 1. SAT clause-violation factorisation

For a clause `c` and a partition of variables into blocks `X` and `Y`, let `f_c,X(x)` equal one when every literal of `c` belonging to `X` is false, and zero otherwise. If the clause has no literals in a block, that block's factor is one. Define `f_c,Y` similarly. The clause is violated exactly when both local factors are one:

\[
 v_c(x,y)=f_{c,X}(x)f_{c,Y}(y).
\]

Summing over clauses gives the violation-count matrix

\[
 V(x,y)=\sum_c f_{c,X}(x)f_{c,Y}(y)=AB^T,
\]

so its real matrix rank is at most the number of clauses. This is a representation identity. The number of block assignments is still exponential in block size, and the rank bound alone does not yield a polynomial-time SAT algorithm.

## 2. Sudoku contraction

Each row of a 4×4 Sudoku grid is one of the 24 permutations of `{1,2,3,4}`. Dense enumeration checks all `24^4` row combinations. Sparse enumeration rejects a partial grid as soon as a column or completed 2×2 box repeats a value. Both methods are checked against the known total of 288 valid 4×4 Sudoku grids.

The reported prefix counts are algorithm-specific counts of surviving partial assignments. They are not wall-clock timings and should not be compared directly with counts from a different implementation.

## 3. Toy SPN diffusion benchmark

Diffusion is the spreading of an input difference across output bits. The benchmark applies the PRESENT 4-bit S-box followed by one of three wiring/mixing layers: identity wiring, the PRESENT 64-bit bit permutation, or a deliberately simple toy XOR mixer. For each input bit, it flips that bit in a fixed 64-bit state and measures the Hamming distance between the corresponding outputs after each round.

An average near 32 changed bits is a useful avalanche-style reference for a 64-bit output, not a proof of security. This benchmark does **not** implement the full PRESENT cipher, does not include its key schedule, and does not assess resistance to differential, linear, or other cryptanalysis. The toy XOR mixer is illustrative, not a standardized or vetted diffusion layer.

## Limitations and interpretation

- Small exhaustive examples cannot establish asymptotic behaviour.
- Matrix rank depends on the chosen representation, field, and variable partition.
- Sparse filtering can reduce explored prefixes without changing worst-case exponential complexity.
- Diffusion metrics are only one aspect of cipher design; strong diffusion does not imply strong cryptography.
- Reproduce results locally before citing them. Record Python/NumPy versions and the exact commit used.

## Licence

MIT. See [`LICENSE`](LICENSE).
