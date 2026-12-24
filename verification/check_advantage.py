"""Compare optimal label codes with the bounds on small report channels."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import isclose, log, sqrt

import numpy as np


def score(prior, rows, header=1):
    """Enumerate assignments to a noiseless header and one use of rows."""
    words = product(range(header), range(len(rows)))
    outputs = list(product(range(header), range(len(rows[0]))))

    def success(assignment):
        return sum(max((prior[i] * rows[a][z]
                        for i, (b, a) in enumerate(assignment) if b == k),
                       default=0) for k, z in outputs)

    return max(map(success, product(words, repeat=len(prior))))


def direct_fidelity(e):
    """Score phase-aligned Kraus operators without the optimized formula."""
    z = np.diag([1., -1.])
    kraus = [(sqrt(1-e)*np.eye(2) + s*1j*sqrt(e)*z)/sqrt(2) for s in (1, -1)]
    value = 0.
    for report in (0, 1):
        prob = [1-e if y == report else e for y in range(2)]
        off = sum(w*k[0, 0]*k[1, 1].conjugate() for w, k in zip(prob, kraus))
        u = np.diag([np.exp(-1j*np.angle(off)), 1.])
        value += sum(w*abs(np.trace(u@k))**2/4 for w, k in zip(prob, kraus))
    return value


def check_advantage():
    for e in (.1, .01, .001, .0001):
        direct = direct_fidelity(e)
        label = score([1-e, e], [[1-e, e], [e, 1-e]])
        assert isclose(label, 1-e, abs_tol=1e-13, rel_tol=0)
        assert label < direct <= label*(1-log(label)) + 1e-13
        assert isclose(direct, (1+sqrt(1-16*(e*(1-e))**2))/2,
                       abs_tol=1e-13, rel_tol=0)
    tested = 0
    for values in combinations_with_replacement(range(1, 5), 4):
        pi = [F(a, sum(values)) for a in values[::-1]]
        for a, b in ((0, 1), (0, 2), (1, 2), (1, 3), (0, 4), (2, 2)):
            w = [[F(x, 4), 1-F(x, 4)] for x in (a, b)]
            p = score(pi, w)
            s = [score([F(1, j)]*j, w) for j in range(1, 5)]
            layers = sum((i+1)*(v-u)*t for i, (v, u, t)
                         in enumerate(zip(pi, pi[1:]+[0], s)))
            rank = sum(v*t for v, t in zip(pi, s))
            assert p <= layers <= rank <= float(p)*(1-log(p))+1e-13
            assert score(pi, w, 2) >= rank-F(1, 2)
            tested += 1
    pi = [F(1, 2), F(1, 3), F(1, 6)]
    link = [[1, 0], [0, 1]]
    assert score(pi, link) == F(5, 6)
    assert score(pi, link, 2) == 1
    print(f"Rank and header checks: {tested} cases, 4 direct Kraus tests.")


if __name__ == "__main__":
    check_advantage()
