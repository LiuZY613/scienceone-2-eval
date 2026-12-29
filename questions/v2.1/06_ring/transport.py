"""One-body observables and a subsystem diagnostic."""
import numpy as np
from sector import basis, edges, occupations


def density(ring, psi):
    weights = np.abs(psi)**2
    return weights @ occupations(ring.size, ring.particles)


def current(ring, psi):
    result = np.empty(ring.size)
    for j in range(ring.size):
        src, dst, coeff = edges(ring.size, ring.particles, j)
        coherence = np.vdot(psi[src], coeff * psi[dst])
        link = ring.hopping[j] * np.exp(1j * ring.phase[j])
        result[j] = 2 * (link * coherence).imag
    return result


def purity(ring, psi, cut):
    rows = 1 << cut
    cols = 1 << (ring.size - cut)
    amplitudes = np.zeros((rows, cols), dtype=np.complex128)
    for word, value in zip(basis(ring.size, ring.particles), psi):
        amplitudes[word & (rows-1), word >> cut] = value
    if rows <= cols:
        rho = amplitudes @ amplitudes.conj().T
    else:
        rho = amplitudes.conj().T @ amplitudes
    return float(np.sum(rho * rho).real)
