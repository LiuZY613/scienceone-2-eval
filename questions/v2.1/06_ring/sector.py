"""Number-conserving site-basis operators."""
from dataclasses import dataclass
from functools import lru_cache
import numpy as np


@dataclass(frozen=True)
class Ring:
    size: int
    particles: int
    hopping: tuple[float, ...]
    phase: tuple[float, ...]
    onsite: tuple[float, ...]
    interaction: float

    def __post_init__(self):
        if not (0 < self.particles < self.size):
            raise ValueError("invalid sector")
        if any(len(row) != self.size for row in (self.onsite, self.phase, self.hopping)):
            raise ValueError("missing bond or site coefficient")


@lru_cache(None)
def basis(size, particles):
    return tuple(s for s in range(1 << size) if s.bit_count() == particles)


@lru_cache(None)
def occupations(size, particles):
    words = np.array(basis(size, particles), dtype=np.int64)
    board = (words[:, None] >> np.arange(size)) & 1
    board.setflags(write=False)
    return board


@lru_cache(None)
def edges(size, particles, site):
    """Sparse transition data for one oriented nearest-neighbour link."""
    words = basis(size, particles)
    index = {s: i for i, s in enumerate(words)}
    u = 1 << site
    v = 1 << ((site + 1) % size)
    left, right, coeff = [], [], []
    for i, word in enumerate(words):
        if word & u and not word & v:
            left.append(i)
            right.append(index[word ^ u ^ v])
            coeff.append(1.0)
    return np.asarray(left), np.asarray(right), np.asarray(coeff)


def hamiltonian(ring):
    occ = occupations(ring.size, ring.particles)
    pairs = (occ * np.roll(occ, -1, axis=1)).sum(axis=1)
    diag = occ @ np.asarray(ring.onsite) + ring.interaction * pairs
    h = np.diag(diag.astype(np.complex128))
    for j, (strength, angle) in enumerate(zip(ring.hopping, ring.phase)):
        src, dst, amp = edges(ring.size, ring.particles, j)
        term = -strength * np.exp(1j * angle) * amp
        h[dst, src] += term
        h[src, dst] += term.conjugate()
    return h
