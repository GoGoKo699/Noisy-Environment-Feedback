# Verification

These deterministic finite checks accompany the analytical results. They do **not** establish the universal theorems, rule out other models, or certify the numerical optimizer as a symbolic proof.

## Reproduce

From the repository root, with Python 3.10 or later:

```sh
python -m pip install -r verification/requirements.txt
python verification/verify_results.py
```

The only external Python dependency is NumPy. The random generator is seeded with `20261217`. The script fails with an assertion if any declared consistency check fails. Floating-point comparisons use absolute tolerances of approximately `2e-10`, relaxed to `2e-8` for the binary one-dimensional numerical search.

## What is checked

| Check | Scope |
| --- | --- |
| Uniform coding bound | 150 random finite rank-one refinements of POVMs, grouped into detector outcomes and passed through finite DMCs. Enumerate all size-$`r`$ frame subsets, check determinant weights sum to one, and compare the spectral upper bound, mean sampled code score and optimal classical code score. |
| Receiver and code construction | For the same cases, construct normalized Choi matrices and random trace-preserving recovery channels, test the recovery effect trace and positivity, and evaluate the decoded-frame correction. The normalized Choi trace distance agrees with the exact random-unitary mixture error. |
| Uniform examples | One noiseless and two noisy report bits for qubit teleportation; binary-erasure reporting for three independent fully dephased qubits; two uniform phase errors through three BSC uses. The two-bit and BEC code successes are respectively $`(1-e)^2`$ and $`(1-e/2)^3`$, and the three-BSC block error is $`3e^2-2e^3`$. |
| General binary-input DMC | 200 finite report channels including asymmetric and zero-probability cases; solve the one-dimensional objective numerically and explicitly construct the recovered Choi matrix. Test 4,800 random detector effects and sampled concavity inequalities against that optimum. |
| Biased BSC | 48 closed-form and boundary examples. Compare the analytic optimum, the numerical general-DMC optimum, the explicit equatorial detector/phase correction, and the error-label-first classical baseline. |
| Mixed-bath transfer | Physical collision Kraus coordinates and Choi branches, hidden replacement, the local Z/X recovery dual, genie benchmark, unrestricted Hadamard attainment, 100 sampled projective branch eigenvalue formulas, and the separable threshold witness. Numerical regression; the exact PPT certificate is in the [sister verifier](https://github.com/GoGoKo699/Mixed-Bath-Feedback-Recovery/blob/6f256504ebe788619119e01d895459f646aa9e2e/verification/verify_noisy_separable_feedback.py). |
| Nonuniform finite-block envelope | 90 random sorted priors with random POVMs, report channels and recovery channels. Check layer weights, weighted spectral and classical bounds for projected POVMs, and the weighted label-first decoder construction; check two exact biased-BSC examples against the layer envelope. |

The code enumerates small classical codebooks only; enumeration is not a scalable communication-code design algorithm. The general binary-input objective is concave by the analytical argument in the science account, not because these samples pass.

## Expected numerical landmarks

`p` denotes the identity probability, and `e` is the classical bit crossover probability.

| $`p`$ | $`e`$ | Coherent optimum fidelity | Optimal half-diamond error | Label-first half-diamond error |
| ---: | ---: | ---: | ---: | ---: |
| 0.75 | 0.25 | 0.830718913883 | 0.169281086117 | 0.250000000000 |
| 0.99 | 0.01 | 0.999607806184 | 0.000392193816 | 0.010000000000 |

The transfer check can also run alone as `python verification/verify_mixed_bath_transfer.py`. Fidelity landmarks: Z/X 0.493125892865949, genie 13/24, unrestricted 0.551776695296637, separable witness 0.501259068720882.

The final output line is `PASS. Finite numerical verification only; universal optimality follows from the analytical proofs.`

Return to the [scientific account](../science/README.md) for hypotheses, exact statements, and proofs.

## Rank bounds and the paid header

Run `python verification/check_advantage.py` or use the full suite. For 210 four-label prior and binary link instances the check enumerates every deterministic encoder, scores the best posterior decision and repeats the calculation with a separate noiseless header bit. Probability sums are rational. The logarithmic bound and four independent corrected Kraus trace comparisons use an absolute tolerance of 1e-13. A three-label example resolves the difference between one and two available report bits. Expect `Rank and header checks: 210 cases, 4 direct Kraus tests.`

These tests examine finite inequalities and the biased witness. The [uniform limiting profile](../science/coherent-advantage.md#the-same-number-of-report-uses) follows from the proof.
