"""Optional audit for proof.md. This is not an official checker."""
from fractions import Fraction as Q
from math import ceil, factorial, fsum, pi, cos, sin


def check_stability():
    side = Q(1, 6)
    radius = Q(3, 2)
    s = 3 * side**2 * Q(5, 2)**2
    assert s == Q(25, 48)
    x = s / (1 - s)
    # Bound exp(x) by Taylor terms through 4 plus a geometric tail.
    upper = sum(x**k / factorial(k) for k in range(5))
    upper += x**5 / factorial(5) / (1 - x / 6)
    assert upper < 4
    core = 10**5 // 4 - 1
    neighbors = (2 * (ceil(radius / side) + 1) + 1)**3
    assert (core - neighbors) // 2 >= 7000
    assert Q(core, 2) < 12500
    print(f"Same-cell lower bound {core}, candidate cells {neighbors}")


def check_preparation():
    # sqrt(3) < 7/4, sqrt(2) in (7/5, 3/2), pi < 22/7.
    assert 3 < Q(7, 4)**2
    assert Q(7, 5)**2 < 2 < Q(3, 2)**2
    margin = 2 * Q(7, 4) / 100
    assert Q(1, 2) - margin > Q(45, 100)
    assert 1 + margin < Q(11, 10)
    assert 1 - (4 * Q(22, 7) / 100)**2 / 2 > Q(1, 2)
    assert 2 / Q(22, 7) > Q(1, 2)
    error = Q(1, 50)
    assert 2 / (Q(3, 2) + error) > 1
    assert 2 * (3 + 12500) < (120 * (Q(7, 5) - error))**2
    assert 1 - error > Q(1, 2)
    assert (1 - 2 * error)**2 / 2 > Q(1, 4)
    # Directly check the stated 180 speed bound using sqrt(2) < 10/7.
    assert 2 < Q(10, 7)**2
    assert 120 * (Q(10, 7) + error) < 180
    assert 180**2 < 10**6
    print("Grid, kinetic spread and pair energy bounds passed")


def check_powers():
    # Each symbol below is an exponent of the transverse length W.
    length, slabs, gap, horizon = 7, 1, Q(11, 2), Q(5, 4)
    slab_length = length - slabs
    population = 2 + length
    slab_population = 2 + slab_length
    separation = gap - (Q(slab_population, 2) + horizon)
    assert separation == Q(1, 4)
    assert gap < slab_length and horizon > 1
    cuts, bins, reciprocal = Q(3, 4), Q(1, 8), -1
    shear = cuts + Q(population, 2) - length - reciprocal
    assert shear == -cuts
    assert 3 * bins + shear == Q(-3, 8)
    assert bins - 6 + Q(population, 2) < Q(-1, 4)
    assert slabs - bins - Q(1, 2) > 0
    # Variant using a W^(-1/8) spread.
    assert 2 / (Q(3, 2) + Q(1, 25)) > 1
    assert 2 * (3 + 12500) < (162 * Q(98, 100))**2
    assert 162 * (Q(10, 7) + Q(1, 25)) < 250
    assert 162 * Q(104, 100) < 200
    assert Q(19, 16) < horizon
    assert Q(19, 16) - Q(1, 8) + reciprocal == Q(1, 16)
    print("Weaker-boost margin and scaling passed")
    print(f"Separation exponent margin {separation}, equilibrium exponent {shear}")
    print(f"Simultaneous-bin equilibrium exponent {3 * bins + shear}")


def check_angular_formula():
    # Midpoint quadrature of the uniform projection onto a fixed axis.
    # In the normalized average its error is at most argument^2/(6 n^2).
    n = 4096
    for argument in (0.0, 0.5, pi, 7.0, 20.0):
        integral = fsum(cos(argument * ((2*j+1) / n - 1)) for j in range(n)) / n
        exact = sin(argument) / argument if argument else 1
        assert abs(integral - exact) <= argument**2 / (6 * n**2) + 1e-14
    print("Spherical phase average passed at five arguments")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Please run without -O so assertions are active.")
    check_stability()
    check_preparation()
    check_powers()
    check_angular_formula()
