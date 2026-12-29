"""Piecewise constant protocols and checkpoints."""
from dataclasses import dataclass
from itertools import accumulate
from bisect import bisect_right
import numpy as np
from sector import Ring, hamiltonian


@dataclass
class Snapshot:
    psi: np.ndarray
    done: int = 0

    def save(self, path):
        np.savez(path, psi=self.psi, steps=np.int64(self.done))

    @classmethod
    def load(cls, path):
        with np.load(path, allow_pickle=False) as data:
            return cls(data["psi"], int(data["steps"]))


class SpectrumCache:
    def __init__(self):
        self.data = {}

    @staticmethod
    def signature(ring):
        flux = round(sum(ring.phase), 12)
        return (ring.size, ring.particles, ring.onsite, ring.hopping, ring.interaction, flux)

    def get(self, ring):
        key = self.signature(ring)
        if key not in self.data:
            self.data[key] = np.linalg.eigh(hamiltonian(ring))
        return self.data[key]


spectra = SpectrumCache()


def evolve(ring: Ring, psi, duration):
    values, modes = spectra.get(ring)
    coeff = modes.T @ psi
    coeff *= np.exp(-1j * values * duration)
    return modes @ coeff


def advance(snapshot, schedule, dt, steps):
    boundaries = list(accumulate(count for count, _ in schedule))
    if steps < 0 or snapshot.done + steps > boundaries[-1]:
        raise ValueError("requested steps outside protocol")
    psi = np.array(snapshot.psi, dtype=np.complex128, copy=True)
    cursor = 0
    while cursor < steps:
        i = bisect_right(boundaries, cursor)
        take = min(steps - cursor, boundaries[i] - cursor)
        psi = evolve(schedule[i][1], psi, dt * take)
        cursor += take
    return Snapshot(psi, snapshot.done + steps)
