# Scientific account

Read in this order:

1. [Model and metrics](model.md): supplied random-unitary dilation, noisy classical channel, all-trial entanglement fidelity and reference-inclusive diamond distance.
2. [Uniform errors: exact classical-coding law](uniform-coding.md): proof through a frame rounding argument, achievable recovery, finite block channels and teleportation examples.
3. [Biased errors: sharp quantum improvement](biased-feedback.md): exact BSC solution, the arbitrary binary-input channel extension, and comparison with label-first reporting.
4. [Mixed-bath transfer: hidden replacement](mixed-bath-transfer.md): exact unrestricted four-symbol optimum and constructive physically separable threshold witness.
5. [General nonuniform errors and the iid rate](rate.md): finite-block spectrum-layer converse, strong converse, and achievability.

## Delimitations

The orthogonality and full-environment assumptions are essential to the account. The exact uniform result is not a capacity statement for arbitrary quantum channels, and the binary nonuniform result is not a general finite-block solution for arbitrary biased errors. Neither the noisy report alphabet nor the input dimension can be treated as a free resource. The mixed-bath instance keeps a specified physical split; it gives a finite-shot witness rather than an exact separable optimum or an LOCC claim. The iid threshold is first order; the boundary, second-order refinement, finite-block nonuniform optimum beyond the binary phase-flip setting, nonorthogonal errors and imperfect access to the purification remain separate questions.

The [related-work account](../references/RELATED_WORK.md) sets out inherited results and the specific operational difference. The [verifier](../verification/README.md) checks finite examples and analytic expressions; it is not a substitute for the proofs.
