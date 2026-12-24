#!/usr/bin/env python3
"""Deterministic finite checks of Noisy Environment Feedback.

The analytical arguments in science/ establish the universal statements. This
script samples POVMs and recovery channels, enumerates small classical codes
and frame subsets, and reconstructs concrete corrected Choi matrices.
"""
from itertools import combinations, combinations_with_replacement, product
import numpy as np
from verify_mixed_bath_transfer import check_mixed_bath_transfer
from check_advantage import check_advantage

TOL = 2e-10
RNG = np.random.default_rng(20261217)
I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1., -1.]).astype(complex)


def herm(a):
    return (a + a.conj().T) / 2


def maxeig(a):
    return float(np.linalg.eigvalsh(herm(a))[-1])


def trdist(a, b):
    return float(np.abs(np.linalg.eigvalsh(herm(a - b))).sum() / 2)


def close(a, b, tol=TOL):
    np.testing.assert_allclose(a, b, atol=tol, rtol=tol)


def random_frame(r, n):
    a = RNG.normal(size=(r, n)) + 1j * RNG.normal(size=(r, n))
    ev, u = np.linalg.eigh(herm(a @ a.conj().T))
    return (u * (1 / np.sqrt(ev))) @ u.conj().T @ a


def random_dmc(ny, nz):
    w = RNG.random((ny, nz))
    return w / w.sum(axis=1, keepdims=True)


def random_recovery(d, nk=3):
    """Kraus matrices via an isometric stacked matrix; trace preserving."""
    a = RNG.normal(size=(nk*d, d)) + 1j*RNG.normal(size=(nk*d, d))
    q, _ = np.linalg.qr(a)
    ks = q.reshape(nk, d, d)
    close(sum(k.conj().T @ k for k in ks), np.eye(d))
    return ks


def choi_vector(u):
    # Normalized |Phi>=sum_i |i>_R |i>_S/sqrt(d). Reference is first.
    d = len(u)
    return (np.kron(np.eye(d), u) @ np.eye(d).reshape(-1)) / np.sqrt(d)


def choi_projector(u):
    v = choi_vector(u)
    return np.outer(v, v.conj())


def unitary_frame(d, r):
    xx = np.roll(np.eye(d), 1, axis=0)
    zz = np.diag(np.exp(2j * np.pi * np.arange(d) / d))
    frame = [np.linalg.matrix_power(xx, x) @ np.linalg.matrix_power(zz, z)
             for x, z in product(range(d), repeat=2)][:r]
    j = np.column_stack([choi_vector(u) for u in frame])
    close(j.conj().T @ j, np.eye(r))
    return frame, j


def conditional_choi(j, priors, effect):
    # For K_i = sqrt(pi_i) U_i, bath E gives coefficient <j|E|i>.
    dp = np.diag(np.sqrt(priors))
    return herm(j @ dp @ effect.T @ dp @ j.conj().T)


def recover(choi, ks):
    d = len(ks[0])
    return herm(sum(np.kron(np.eye(d), k) @ choi @ np.kron(np.eye(d), k.conj().T)
                    for k in ks))


def ent_fidelity(choi):
    d = round(np.sqrt(len(choi)))
    phi = choi_vector(np.eye(d))
    return float((phi.conj() @ choi @ phi).real)


def classical_opt(w, r, priors=None):
    """Return exact finite exhaustive optimum and one codebook.

    Uniform priors permit sorting codewords because messages are exchangeable.
    For nonuniform priors every assignment is enumerated. Duplicates allowed.
    """
    if priors is None:
        priors = np.full(r, 1/r)
        if r >= len(w):
            # Include all available symbols; extra repeated symbols cannot help.
            choices = [tuple(range(len(w))) + (0,) * (r - len(w))]
        else:
            choices = combinations_with_replacement(range(len(w)), r)
    else:
        priors = np.array(priors, dtype=float)
        choices = product(range(len(w)), repeat=r)
    return max((float(np.max(w[list(s)] * priors[:, None], axis=0).sum()), tuple(s))
               for s in choices)


def label_code_choi(w, frame, codebook, priors):
    table = np.array(priors)[:, None] * w[list(codebook)]
    decoder = table.argmax(axis=0)
    d = len(frame[0])
    out = np.zeros((d*d, d*d), dtype=complex)
    success = 0.
    for i, j in product(range(len(frame)), range(w.shape[1])):
        prob = table[i, j]
        k = decoder[j]
        out += prob * choi_projector(frame[k].conj().T @ frame[i])
        if k == i:
            success += prob
    close(np.trace(out), 1.)
    close(ent_fidelity(out), success)
    # The ideal Choi vector is orthogonal to every wrong-correction Choi
    # vector. Thus trace distance on this input attains the mixture upper
    # bound 1-success on the reference-inclusive half-diamond distance.
    close(trdist(out, choi_projector(np.eye(d))), 1 - success)
    return success, out


def check_uniform():
    tested = 0
    largest_violation = 0.
    for d, r, n, ny, nz in [(2, 2, 5, 3, 4), (2, 3, 6, 4, 4), (3, 4, 7, 4, 5)]:
        frame, j = unitary_frame(d, r)
        priors = np.full(r, 1/r)
        for _ in range(50):
            v = random_frame(r, n)
            labs = RNG.integers(ny, size=n)
            w = random_dmc(ny, nz)
            es = np.array([v[:, labs == i] @ v[:, labs == i].conj().T for i in range(ny)])
            close(sum(es), np.eye(r))
            fs = np.einsum("yz,yij->zij", w, es)
            ub = sum(maxeig(f) for f in fs) / r
            opt, code = classical_opt(w, r)
            expect, mass = 0., 0.
            for S in combinations(range(n), r):
                vs = v[:, S]
                prob = abs(np.linalg.det(vs))**2
                mass += prob
                expect += prob * np.max(w[labs[list(S)]], axis=0).sum()/r
            close(mass, 1.)
            assert ub <= expect + TOL and expect <= opt + TOL
            largest_violation = max(largest_violation, ub - opt)
            # Check one concrete strict score from arbitrary TP recoveries;
            # the Choi-effect upper bound must hold even for these recoveries.
            scored = np.zeros((d*d, d*d), dtype=complex)
            for f in fs:
                state = conditional_choi(j, priors, f)
                ks = random_recovery(d)
                scored += recover(state, ks)
                h = sum(np.kron(np.eye(d), k.conj().T) @ choi_projector(np.eye(d))
                        @ np.kron(np.eye(d), k) for k in ks)
                close(np.trace(h), 1.)
                assert np.linalg.eigvalsh(herm(h))[0] >= -TOL
                assert np.trace(h @ state).real <= maxeig(f)/r + TOL
            close(np.trace(scored), 1.)
            assert ent_fidelity(scored) <= ub + TOL
            attained, _ = label_code_choi(w, frame, code, priors)
            close(attained, opt)
            tested += 1
    print(f"Uniform frame/DMC checks: {tested}; maximum bound violation {largest_violation:.3g}")
    return tested


def bsc(e):
    return np.array([[1-e, e], [e, 1-e]])


def bec(e):
    return np.array([[1-e, 0, e], [0, 1-e, e]])


def tensor_power(a, k):
    out = np.array([[1.]])
    for _ in range(k):
        out = np.kron(out, a)
    return out


def check_uniform_examples():
    # Standard two-bit noisy teleportation: Pauli frame and two BSC uses.
    frame = [I2, X, Y, Z]
    for e in [0., .01, .1, .25, .5]:
        w = tensor_power(bsc(e), 2)
        opt, code = classical_opt(w, 4)
        close(opt, (1-e)**2)
        success, _ = label_code_choi(w, frame, code, np.full(4, .25))
        close(success, opt)
    # Three independent completely dephased qubits and three BEC reports.
    frame = [np.kron(np.kron(a, b), c) for a,b,c in product([I2,Z], repeat=3)]
    for e in [0., .1, .5, 1.]:
        w = tensor_power(bec(e), 3)
        opt, code = classical_opt(w, 8)
        close(opt, (1-e/2)**3)
        success, _ = label_code_choi(w, frame, code, np.full(8, .125))
        close(success, opt)
    # Noiseless one-bit qubit teleportation: one of four equiprobable
    # labels decoded on each of two outcomes, so F_e = 1/2.
    frame = [I2, X, Y, Z]
    opt, code = classical_opt(np.eye(2), 4)
    close(opt, .5)
    attained, _ = label_code_choi(np.eye(2), frame, code, np.full(4, .25))
    close(attained, opt)
    # A two-label block with three BSC report uses. Exhaustively verify
    # the repetition/majority performance while allowing any two codewords.
    for e in [0., .01, .1, .25, .5]:
        w = tensor_power(bsc(e), 3)
        opt, code = classical_opt(w, 2)
        close(1-opt, 3*e**2-2*e**3)
        attained, _ = label_code_choi(w, [I2,Z], code, [.5,.5])
        close(attained, opt)
    print("Uniform teleportation, 3-qubit dephasing/BEC, and 3-BSC repetition examples: 15")


def binary_projector(x):
    """Rank-one bath effect with Z component x and purely imaginary off-diagonal."""
    x = float(np.clip(x, -1, 1))
    return (I2 + x * Z + np.sqrt(max(0., 1-x*x)) * Y)/2


def binary_score(p, w, x):
    """Analytic rank-one optimum receiver score for this projector angle."""
    a,b = w
    t = ((a+b) + (2*p-1) * (a-b) * x)/2
    det = p*(1-p)*a*b
    radicand = t*t - 4*det
    assert np.min(radicand) >= -TOL
    return (1 + np.sqrt(np.maximum(0., radicand)).sum())/2


def maximize_concave(fn):
    """Numerical one-dimensional maximum; compare closed interval endpoints.

    Golden search is a finite check of the analytical concavity argument.
    """
    lo, hi = -1., 1.
    q = (np.sqrt(5.)-1)/2
    l = hi-q*(hi-lo)
    r = lo+q*(hi-lo)
    fl, fr = fn(l), fn(r)
    for _ in range(80):
        if fl > fr:
            hi, r, fr = r, l, fl
            l = hi-q*(hi-lo)
            fl = fn(l)
        else:
            lo, l, fl = l, r, fr
            r = lo+q*(hi-lo)
            fr = fn(r)
    return max((fn(x), x) for x in [-1., 0., 1., l, r, (lo+hi)/2])


def spectral_upper(p, w, e):
    dp = np.diag(np.sqrt([p, 1-p]))
    fs = [a*e+b*(I2-e) for a,b in zip(*w)]
    return sum(maxeig(dp @ f @ dp) for f in fs)


def binary_corrected_choi(p, w, x):
    """Explicit environment basis, noisy report, and conditional phase alignment."""
    e = binary_projector(x)
    j = np.column_stack([choi_vector(I2), choi_vector(Z)])
    out = np.zeros((4, 4), dtype=complex)
    attenuation = 0.
    for a,b in zip(*w):
        f = a*e+b*(I2-e)
        rho = conditional_choi(j, [p, 1-p], f)
        # rho has support |00>, |11>; c = coefficient on |00><11| times 2.
        c = 2*rho[0,3]
        correction = np.diag([1., np.exp(1j * np.angle(c))])
        out += recover(rho, [correction])
        attenuation += abs(c)
    # A dephasing channel: input coherences multiplied by real attenuation.
    target = np.array([[1,0,0,attenuation], [0,0,0,0], [0,0,0,0],
                       [attenuation,0,0,1]], dtype=complex)/2
    close(out, target)
    close(np.trace(out), 1.)
    close(ent_fidelity(out), (1+attenuation)/2)
    close(trdist(out, choi_projector(I2)), (1-attenuation)/2)
    # Since this is a mixture of I and Z, trace distance equals half-diamond.
    return ent_fidelity(out), (1-attenuation)/2


def sample_effect():
    a = RNG.normal(size=3)
    a /= np.linalg.norm(a)
    pp = (I2+a[0]*X+a[1]*Y+a[2]*Z)/2
    lo, hi = sorted(RNG.random(2))
    return lo*I2+(hi-lo)*pp


def check_binary_dmc():
    effects = 0
    channels = 0
    for p in [.5, .51, .6, .75, .8, .9, .99, 1.]:
        # Include endpoints: noiseless BSC, BEC, completely noisy report,
        # asymmetric zero-probability events, plus random report channels.
        wmats = [bsc(e) for e in [0., .01, .1, .25, .49, .5]]
        wmats += [bec(.4), bec(1.), np.array([[1.,0.,0.], [.2,.3,.5]])]
        wmats += [random_dmc(2, 2+i%4) for i in range(16)]
        for w in wmats:
            opt,x = maximize_concave(lambda v: binary_score(p,w,v))
            baseline,_ = classical_opt(w, 2, [p,1-p])
            assert opt >= baseline-TOL
            close(spectral_upper(p,w,binary_projector(x)), opt, tol=2e-8)
            att,delta = binary_corrected_choi(p, w, x)
            close(att, opt, tol=2e-8)
            close(delta, 1-opt, tol=2e-8)
            for _ in range(24):
                e = sample_effect()
                assert spectral_upper(p,w,e) <= opt+2e-8
                a,b = sorted(RNG.uniform(-1, 1, 2))
                t = RNG.random()
                assert binary_score(p,w,t*a+(1-t)*b) >= t*binary_score(p,w,a)+(1-t)*binary_score(p,w,b)-TOL
                effects += 1
            channels += 1
    print(f"Binary-input report channels: {channels}; sampled effects/concavity checks: {effects}")
    return channels


def check_bsc_formula():
    tests = 0
    for p,e in product([.5, .51, .6, .75, .8, .9, .99, 1.], [0., .01, .1, .25, .49, .5]):
        f = (1+np.sqrt((2*p-1)**2+4*p*(1-p)*(1-2*e)**2))/2
        opt,x = maximize_concave(lambda v: binary_score(p,bsc(e),v))
        close(f,opt,tol=2e-8)
        close(f,binary_score(p,bsc(e),0.))
        att,delta = binary_corrected_choi(p,bsc(e),0.)
        close(f,att)
        close(delta,1-f)
        base,_ = classical_opt(bsc(e),2,[p,1-p])
        close(base,max(p,1-e))
        if .5 < p < 1. and 0. < e < .5:
            assert f > base
        else:
            close(f,base)
        tests += 1
    print(f"Biased BSC closed-form/endpoints: {tests}")
    for p,e in [(0.75, 0.25), (0.99, 0.01)]:
        f = binary_score(p,bsc(e),0.)
        base = max(p,1-e)
        print(f"p(I)={p:.2f}, crossover={e:.2f}: F={f:.12f}, half-diamond={1-f:.12f}, label-first error={1-base:.12f}")




def check_nonuniform_envelope():
    """Test sorted-prior layer decomposition on finite random instances."""
    tested = 0
    for d,r,n,ny,nz in [(2,2,5,3,4), (2,3,6,4,4), (3,4,7,4,5)]:
        frame,j = unitary_frame(d,r)
        for _ in range(30):
            pi = np.sort(RNG.dirichlet(np.ones(r)))[::-1]
            gaps = pi - np.r_[pi[1:], 0.]
            alpha = np.arange(1, r+1)*gaps
            close(alpha.sum(), 1.)
            close(pi, np.cumsum(gaps[::-1])[::-1])
            v = random_frame(r,n)
            labs = RNG.integers(ny, size=n)
            w = random_dmc(ny,nz)
            es = np.array([v[:,labs==i] @ v[:,labs==i].conj().T for i in range(ny)])
            close(es.sum(axis=0), np.eye(r))
            bs = np.einsum("yz,yij->zij", w,es)
            dp = np.diag(np.sqrt(pi))
            spectral = sum(maxeig(dp @ b @ dp) for b in bs)
            layer_score = np.array([sum(maxeig(b[:k,:k]) for b in bs)/k
                                    for k in range(1,r+1)])
            uniform_score = np.array([classical_opt(w,k)[0] for k in range(1,r+1)])
            envelope = alpha@uniform_score
            assert np.all(layer_score <= uniform_score+TOL)
            assert spectral <= alpha@layer_score+TOL
            assert alpha@layer_score <= envelope+TOL
            scored = sum(recover(conditional_choi(j,pi,b),random_recovery(d))
                         for b in bs)
            close(np.trace(scored), 1.)
            assert ent_fidelity(scored) <= spectral+TOL
            assert trdist(scored,choi_projector(np.eye(d))) >= 1-envelope-TOL
            baseline,code = classical_opt(w,r,pi)
            assert baseline <= envelope+TOL
            actual,_ = label_code_choi(w,frame,code,pi)
            close(actual,baseline)
            tested += 1
    # For the biased BSC examples the exact coherent optimum lies strictly
    # between the weighted label-first lower bound and this layer upper bound.
    for p,e,upper in [(0.75,0.25,0.875),(0.99,0.01,0.9998)]:
        envelope = (2*p-1) + 2*(1-p)*(1-e)
        close(envelope,upper)
        assert max(p,1-e) < binary_score(p,bsc(e),0.) < envelope
    print(f"Nonuniform finite-block layer-envelope checks: {tested}; biased examples: 2")


def main():
    check_uniform()
    check_uniform_examples()
    check_binary_dmc()
    check_bsc_formula()
    check_nonuniform_envelope()
    check_advantage()
    check_mixed_bath_transfer()
    print("PASS. Finite numerical verification only; universal optimality follows from the analytical proofs.")


if __name__ == "__main__":
    main()
