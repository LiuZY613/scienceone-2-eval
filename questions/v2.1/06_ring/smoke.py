"""Original lab check: homogeneous, time-independent ring."""
import numpy as np
from sector import Ring, basis, hamiltonian
from transport import current, density, purity
from protocol import Snapshot, advance


def main():
    r = Ring(7, 3, (1.,)*7, (0.,)*7, (0.,)*7, .35)
    psi = np.zeros(len(basis(7, 3)), complex)
    psi[0] = 1
    h = hamiltonian(r)
    assert np.allclose(h, h.conj().T)
    assert np.allclose(current(r, psi), 0)
    assert abs(purity(r, psi, 3)-1) < 1e-12
    end = advance(Snapshot(psi), [(20, r)], .05, 20)
    assert end.done == 20
    assert abs(np.linalg.norm(end.psi)-1) < 1e-12
    assert abs(density(r, end.psi).sum()-3) < 1e-12
    assert abs(np.vdot(psi, h @ psi) - np.vdot(end.psi, h @ end.psi)) < 1e-12
    print("lab smoke check OK")


if __name__ == "__main__":
    main()
