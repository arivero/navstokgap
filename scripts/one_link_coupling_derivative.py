"""Checks for notes/derivatives-through-refinement.md: the coupling derivative of one SU(3) link, and the two countermodels.
Needs NumPy; runs in a few seconds."""
import math

import numpy as np

N = 160
theta = 2 * np.pi * np.arange(N) / N
a, b = np.meshgrid(theta, theta, indexing="ij")
z = np.array([np.exp(1j * a), np.exp(1j * b), np.exp(-1j * (a + b))])
vandermonde = (z[0] - z[1]) * (z[0] - z[2]) * (z[1] - z[2])
regular = np.abs(vandermonde) > 1e-7
z, vandermonde = z[:, regular], vandermonde[regular]
haar = np.abs(vandermonde) ** 2 / 6 / N ** 2
trace = z.sum(axis=0).real


def character(p, q):
    """Weyl's formula for the representation (p, q)."""
    x = z[:, None, :] ** np.array([p + q + 2, q + 1, 0])[None, :, None]
    det = (x[0, 0] * (x[1, 1] * x[2, 2] - x[1, 2] * x[2, 1]) - x[0, 1] * (x[1, 0] * x[2, 2] - x[1, 2] * x[2, 0])
           + x[0, 2] * (x[1, 0] * x[2, 1] - x[1, 1] * x[2, 0]))
    return det / vandermonde


def link(beta, chi):
    """log c_r + constant common to all r, and beta d/dbeta log c_r, for the weight exp((beta/3) Re tr U)."""
    weight = haar * np.exp(beta / 3 * (trace - 3))
    dim = character_dimension(chi)
    c = np.sum(np.conj(chi) * weight).real / dim
    return c, beta * np.sum(np.conj(chi) * trace / 3 * weight).real / dim / c


def character_dimension(chi):
    return round(float(np.sum(np.abs(chi) ** 2 * haar)) ** 0.5) * DIMENSION[id(chi)]


DIMENSION = {}
chars = {}
for p in range(9):
    for q in range(p + 1):
        chi = character(p, q)
        DIMENSION[id(chi)] = (p + 1) * (q + 1) * (p + q + 2) // 2
        chars[p, q] = chi
        assert abs(np.sum(np.abs(chi) ** 2 * haar) - 1) < 1e-9          # orthonormal characters

cases, slack, largest = 0, math.inf, 0.0
for beta in (2.0, 6.0, 12.0, 30.0, 60.0):
    c0, slope0 = link(beta, chars[0, 0])
    for (p, q), chi in chars.items():
        if p + q == 0:
            continue
        c, slope = link(beta, chi)
        if c < 1e-9 * c0:                                                # below the accuracy of the sum
            continue
        energy = -math.log(c / c0)
        cases += 1
        slack = min(slack, slope - (p + q))                              # Proposition 1
        largest = max(largest, abs(slope0 - slope) / energy)             # quotient of Proposition 2
assert slack > 0
assert 1.15 < largest < 1.16
print(f"{cases} cases: beta d/dbeta log c_r - |r| >= {slack:.3f}; largest quotient {largest:.3f}")

# leading coefficient of the character expansion: c_r ~ m |r|-th power of beta/6 for small beta
for (p, q) in ((1, 0), (1, 1), (2, 1), (3, 0)):
    c, slope = link(0.05, chars[p, q])
    assert abs(slope - (p + q)) < 0.05

# the Lemma of section 2 on g(t) = eps sin(w t): the bound holds with a factor of two to spare
for eps, w in ((1e-3, 7.0), (1e-5, 40.0)):
    k = eps * w * w
    assert eps * w <= 2 * math.sqrt(k * eps) + 1e-15

# countermodels of section 4: the values converge, the derivatives at zero do not
f = lambda e: math.exp(-e * e)
for step in (1e-2, 1e-4):
    phi = lambda t: math.cos(0.4 + step * math.sin(t / step)) ** 2 * f(1.0) + math.sin(0.4 + step * math.sin(t / step)) ** 2 * f(2.0)
    h = step * 1e-3
    assert abs(phi(0.3) - phi(0.0)) <= 2 * step
    assert abs((phi(h) - phi(-h)) / (2 * h) + math.sin(0.8) * (f(1.0) - f(2.0))) < 1e-5
print("lemma and countermodels hold")
