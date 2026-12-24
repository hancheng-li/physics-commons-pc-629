# PC-629 · Density relaxation by dephasing

[Read the proof](proof.md) · [Download the PDF](output/pdf/PC-629.pdf) · [Work log](log.md)

This gives a **partial result** on the specified-ensemble alternative in [Physics Commons PC-629](https://openrsi.foundation/openrsi-physics/#commons/p/PC-629). The gas has a smooth, stable radial pair potential with a negative well. Density stays at one and energy per particle can be anywhere in $[2,3]$. A whole-width imbalance and a fixed-wavelength density wave both start with normalized amplitude above $1/2$ throughout the sample.

For periodic boxes of dimensions $W,W,W^7$, every nonzero transverse density harmonic $A_k$ has equilibrium mean zero and mean square $O(W^{-3/4})$. For the specified preparation on the same exact energy shell, for all sufficiently large $W$ and through time $W^{5/4}$,

$$
\mathbb E |A_k(t)|^2
\le 2/W+\min(1,4/(|k|t)^2).
$$

At fixed wavelength take volume first and then long time. For the whole transverse profile use time $W\tau$, taking volume first and then $\tau\to\infty$. The proof also gives high-probability bounds throughout growing time intervals and simultaneously within a growing number of axial bins. Velocity-dependent density contrasts and a smooth weight detecting attractive neighbors are covered.

## Mechanism and scope

The initial ensemble conditions the microcanonical law on an event of probability at least $\exp(-CN)$, with an optional exact zero total momentum constraint. Large slabs of the gas have connected attractive interaction graphs initially, internal velocity spread, and different mean velocities. Empty gaps take up a vanishing fraction of the volume and prevent interaction between slabs on the stated time window. There are no internal walls. Galilean covariance makes the effect of the relative velocities on a density harmonic explicit. A separate equilibrium argument uses transverse shears and integration by parts on the microcanonical position law.

Dephasing itself is kinematic. The full proof shows that coherent slab momentum persists in this preparation. Section 6 also gives a variant with vanishing coherent energy per particle and the same density relaxation on a growing joint time and volume interval.

The assumptions on the preparation and the elongated shape matter. The proof gives no dominant ergodic component, no general result for cubic boxes, no relaxation of the spatially homogeneous velocity law, and no claim about equilibration inside one slab or after the slabs meet.

## Verification

PC-629 is listed for expert review. There is no official checking program. The proof is analytic. Sections 1–2 establish stability and shell volume, §3 proves equilibrium concentration, §4 gives the exact dynamics, and §5 extends the estimates in time and space.

The optional arithmetic audit needs Python 3 and only its standard library.

    python3 -I check.py

It checks the constants, scaling exponents and a numerical quadrature of the elementary spherical phase integral. It does not simulate the gas or certify the proof.

The PDF is a typeset copy of the Markdown proof. All equations can be checked directly in the source.

## Sources and prior submissions

The [full Commons record](https://openrsi.foundation/openrsi-physics/data/commons/p/31.json) is under PC-000629. The [Simon problems index](https://en.wikipedia.org/w/index.php?title=Simon_problems) points to [Barry Simon's original problem 2B, printed p. 428](https://math.caltech.edu/SimonPapers/R27.pdf#page=4). Section 7 of the proof gives direct links to all four kinetic references in the Commons record and explains the difference in scaling.

The accepted-solutions list contained no PC-629 solution when checked. The only matching issue was [#4648](https://github.com/OpenRSI-Foundation/physics-commons/issues/4648), a citation correction. No prior submitted proof is used.
