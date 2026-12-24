# Dephasing of bulk density contrasts in a three-dimensional gas with attraction

## Result and scope

**Partial result.** For all sufficiently large $W$, through $T_W=W^{5/4}$ the slabs never interact. The decay bound (1) comes from free Galilean translation of independently boosted slabs. It holds even with non-interacting or non-thermalizing internal motions. Coherent slab motion and vacuum gaps persist. No decay of the within-slab density bias is proved, so it may persist as well. The proof controls the sum of the contrasts and gives no decay estimate inside one slab.

This is a construction for the specified-observable alternative in [Physics Commons PC-629](https://openrsi.foundation/openrsi-physics/#commons/p/PC-629). A single isolated Hamiltonian gas is prepared with the same density imbalance in many large regions. Their relative velocities have a spread. Their contributions to a spatial mode lose phase coherence even if the internal motion in each region retains correlations indefinitely. We compare with the actual microcanonical measure of the interacting gas and prove concentration for individual samples, including over an interval of times.

The construction uses periodic, increasingly elongated three-dimensional boxes. The density is one, the particle mass is one, and energy per particle $e$ can be **any fixed number in $[2,3]$**. Neither the potential nor the density is scaled. The initial law is a conditioning of the full energy shell on a set of measure at least $\exp(-CN)$. There is also a version with exactly zero total momentum. In each region the initial graph of attractive interactions is connected.

Here and below $W$ tends to infinity through even integers. The box dimensions are $W,W,L$ with $L=W^7$, so $N=V=W^9$. Every side diverges and a fixed-width boundary layer occupies a vanishing volume fraction. Write $q_i=(x_i,y_i,z_i)=(r_i,z_i)$ and denote the momenta by $p_i$. For a nonzero transverse wave vector $k\in (2\pi/W)\mathbb Z^2$, define

$$
A_k=\frac1N\sum_i e^{\,i k\cdot r_i}.
$$

Let $\mu_W$ be equilibrium at energy $eN$ and $\nu_W$ the preparation in §2, with the same choice of momentum constraint for both. Write $\Phi_t$ for Hamiltonian evolution. We prove the following.

1. **Bulk bias.** In every prepared sample, $\operatorname{Re} A_k>1/2$ at both $k=(4\pi,0)$ and $k=(2\pi/W,0)$. The same inequalities hold within every prepared region after normalizing by its population.
2. **Equilibrium.** Uniformly over the nonzero transverse wave vectors,
   $$
   \mathbb E_{\mu_W} A_k=0,\qquad
   \mathbb E_{\mu_W}|A_k|^2\le C W^{-3/4}.
   $$
3. **Relaxation.** For all sufficiently large $W$ and $0\le t\le T_W=W^{5/4}$,
   $$
   \mathbb E_{\nu_W}|A_k\circ\Phi_t|^2
   \le \frac{2}{W}+\min\!\left(1,\frac{4}{|k|^2t^2}\right).
   \tag{1}
   $$
   Use 1 for the minimum at $t=0$. In all subsequent bounds of this form take the minimum to be one whenever the denominator vanishes, including $td+\lambda=0$ in (15) and (16). Thus for a fixed nonzero wave vector in $2\pi\mathbb Z^2$,
   $$
   \lim_{t\to\infty}\limsup_{W\to\infty}
   \mathbb E_{\nu_W}|A_k\circ\Phi_t|^2=0.
   \tag{2}
   $$
   For a box-scale harmonic $k=2\pi m/W$ with fixed $m\in\mathbb Z^2\setminus\{0\}$, replace $t$ inside the expectation by $W\tau$ and take $W\to\infty$ before $\tau\to\infty$. The bounds hold along **every** joint sequence with $t\le T_W$ and $|k|t\to\infty$. There is no assumption of convergence in volume at each intermediate time.

In particular, for any continuous function $f$ on the unit two-torus, the measured transverse profile

$$
\frac1N\sum_i f(r_i(t)/W)
$$

converges in mean square to $\int_{\mathbb T^2} f(u)\,du$ in the box-scale limit just stated. The same is true at equilibrium as $W\to\infty$. This follows by uniform trigonometric approximation, since the empirical measure has mass one. The fixed-period profile $N^{-1}\sum_i f(r_i(t)\bmod 1)$ has the corresponding property in (2). In both cases a smooth test detecting the initial bias was given in item 1. In §5 we prove persistence across growing time intervals, simultaneously in a growing number of axial bins. We also treat velocity-dependent contrasts and particles with neighbors on the attractive side of the well.

The result concerns these observables and preparations. A second preparation in §6 also gives relaxation in a joint limit with vanishing kinetic energy per particle in coherent slab motion. It leaves the dominant-ergodic-component question open, as well as equilibration of the spatially homogeneous velocity law, local thermalization inside a region, and general preparations in boxes of bounded aspect ratio.

## 1. Hamiltonian, stability and equilibrium

Use the periodic distance for pairs, with the fixed smooth radial potential

$$
b(s)=
\begin{cases}
\exp[-s/(1-s)] & 0\le s<1,\\
0 & s\ge 1,
\end{cases}
\qquad
\phi(d)=10^5 b\big((5d/2)^2\big)-b\big((2d/3)^2\big).
$$

The core is positive at zero. For $2/5<d<3/2$, $\phi(d)<0$ and $\phi'(d)>0$, so the radial force points inward. The well is followed by a smooth cutoff at $R=3/2$. Since every side exceeds $2R$ for large $W$, the interaction is smooth across the periodic seams. Define

$$
U=\sum_{i<j}\phi(|q_i-q_j|),\qquad
H=\tfrac12\sum_i |p_i|^2+U.
$$

**Counting pairs.** Partition space into cubes of side $1/6$ and denote their occupancies by $m_c$. In a single cube $(5d/2)^2\le25/48$ and $b(25/48)=\exp(-25/23)>1/4$. Thus a same-cube pair contributes at least $24999$. A cube has at most $21^3$ candidate neighboring cubes, counting itself, within range, since the index differences are at most 10 in each coordinate. Each other pair contributes at least $-1$. Applying $2m_cm_{c'}\le m_c^2+m_{c'}^2$ gives

$$
U\ge \frac{24999}{2}\left(\sum_c m_c^2-N\right)
      -\frac{21^3}{2}\sum_c m_c^2
  \ge 7000\sum_c m_c^2-BN,\qquad B=12500 .
\tag{3}
$$

The same proof works in Euclidean space or for any subset, replacing $N$ by the subset's size. On $U\le eN$, (3) bounds both $\sum_c m_c^2$ and the number of pairs within range by $CN$. Kinetic energy on the shell is at most $(3+B)N$. Thus the smooth finite-particle dynamics is complete. Throughout, $C$ denotes a finite constant independent of $W$, time and the wave vector, which may change between estimates.

**Shell law.** Use normalized Liouville measure $\delta(H-eN)\,dq\,dp$ on the energy shell. Either allow all momenta or restrict the momentum Lebesgue factor to the linear subspace $\sum_i p_i=0$. Set $D=3N$ or $3N-3$, respectively, $\alpha=D/2-1$, and $K(q)=(eN-U(q))_+$. Integrating the momentum radius gives the position law

$$
d\mu^q_W=Z^{-1}K(q)^{\alpha}\,dQ(q),\qquad Z=\mathbb E_Q K^{\alpha},
\tag{4}
$$

where $Q$ is independent uniform placement in the box. Given $q$, the momenta are uniform on the sphere of radius $\sqrt{2K}$ in the chosen space. This also defines the law by the weak limit of normalized thin shells, by radial integration and dominated convergence at each fixed $W$. Invariance follows from Liouville's theorem and conservation of energy and total momentum. On the zero-momentum subspace one can also see volume preservation directly in orthogonal center and relative coordinates. No regularity assumption on the level set at $p=0$ is needed.

## 2. Preparation and its measure

Divide the box in $z$ into $W$ consecutive slabs of length $\ell=W^6$. In each allow particles initially only in its central interval of length $\ell-g$, with $g=W^{11/2}$. The empty gaps thus occupy fraction $W^{-1/2}$. These are conditions on positions at time zero. There are **no internal walls**. Each slab must contain exactly $n=W^8$ particles. All particle sets indexed by slab refer to their initial membership.

Condition $\mu_W$ on the following event in addition to the slab requirements.

* In each slab all pair distances exceed $0.45$, and the graph with edges at distances less than $1.1$ is connected. Both sample means of $\cos(4\pi x_i)$ and of $\cos(2\pi x_i/W)$ in the slab exceed $1/2$.
* In each slab $a$ put $v_a=n^{-1}\sum_{i\in a}p_i$ and require $\tfrac12\sum_{i\in a}|p_i-v_a|^2>n/4$.
* Group slabs into disjoint consecutive pairs $(a,b)$. For each pair require
  $$
  u=\frac{v_a-v_b}{2},\qquad |u|>1/2,\qquad
  \tfrac12\sum_{i\in a\cup b}|p_i|^2<10^6 n.
  \tag{5}
  $$

This defines $\nu_W$. All conditions are permutation invariant. In particular, this preparation allows a fixed amount of random kinetic energy per particle within every slab. The restrictions on the momenta are invariant under rotating each $u$ independently while holding $w=(v_a+v_b)/2$ and the internal velocities fixed.

**Position volume.** To bound the measure from below, use the following auxiliary placements only for counting. In each slab take a product grid with $W$ values of $x$, namely $j/2$ for $j=-W/2,\dots,W/2-1$ modulo $W$, and $W$ equally spaced $y$ values at unit spacing. Take $\ell$ equally spaced $z$ values at interval midpoints of the central allowed segment, with spacing $1-W^{-1/2}$. There are $n$ sites per slab. Allow an independent displacement of less than $1/100$ in each coordinate from each site. For large $W$ these disjoint cubes remain inside the allowed region. The minimum interparticle distance is at least $0.5-2\sqrt{3}/100>0.45$, and grid-neighbor distances are less than $1.1$. The grid graph is connected in each slab. The first cosine average is at least $\cos(4\pi/100)$ and the second tends uniformly to $2/\pi$ by Riemann summation. All interactions have nonpositive energy.

Write $v_*=(2/100)^3$. With one particle per cube and all label permutations, the $Q$-probability is $N!(v_*/V)^N\ge(v_*/\exp(1))^N=\exp(-c_0 N)$, since $V=N$. In particular,

$$
\exp(-c_0N)(2N)^{\alpha}\le Z\le ((3+B)N)^{\alpha}.
\tag{6}
$$

These positions have $\mu^q_W$-probability at least $\exp(-C N)$. Equation (6) also gives, for some fixed $\kappa>0$ small enough,

$$
\mu_W\{K<\kappa N\}\le \exp(c_0N)(\kappa/2)^{\alpha}
\le \exp(-c N).
\tag{7}
$$

**Momentum volume.** For every placement just counted, $2N\le K\le(3+B)N$. Generate the conditional momentum direction by projecting $N$ independent standard Gaussian three-vectors onto the chosen momentum space, then normalizing. As target vectors use $+e_x$ on the first slab of each pair and $-e_x$ on the second, adding $+e_y$ to half the particles in every slab and $-e_y$ to the other half. Here $e_x,e_y$ are coordinate unit vectors. These targets have sum zero and squared norm $2N$.

The event that each Gaussian vector is within Euclidean distance $1/100$ of its target has probability $\ge\exp(-CN)$. After the optional projection, which subtracts the sample mean, each error is at most $1/50$. The common multiplier for the sphere radius is between

$$
\frac{2}{\sqrt{2}+1/50}>1
\quad\text{and}\quad
\frac{\sqrt{2(3+B)}}{\sqrt{2}-1/50}<120 .
$$

Before this multiplier, each relative mean $u$ has magnitude at least $1-1/50$, and each deviation from its own slab mean has magnitude at least $1-2/50$. After multiplication each speed is below $120(\sqrt{2}+1/50)<180$. Hence all momentum requirements hold. Combining with (6) proves the claimed lower bound on the probability of the conditioning event. In particular $D_{\rm KL}(\nu_W\Vert \mu_W)\le CN$.

The initial attractive forces are active for a positive time even uniformly in volume in the following sense. There are $N-W$ edges in the union of spanning trees of the initial graphs. Their degrees are bounded by a constant, by packing disjoint balls of radius $0.45/2$ around neighboring particles. The kinetic bound and Cauchy–Schwarz give

$$
\sum_i\sup_{0\le t\le t_0}|q_i(t)-q_i(0)|^2
\le 2(3+B)N t_0^2.
$$

Thus for some fixed $t_0>0$ the particles moving more than $0.01$ by any time up to $t_0$ touch fewer than half the tree edges. All other edges stay at distances in $[0.43,1.12]$, where $\phi'$ has a strictly positive minimum.

## 3. Equilibrium concentration by a slow shear

Translation symmetry gives zero mean for $A_k$ but alone gives no bound on its size in an individual sample. We prove the bound for a slightly larger class. Let $\zeta(z)$ be any measurable complex function with $|\zeta|\le1$. For the unweighted case take $h_i=1$. A second choice selects particles with neighbors in the attractive annulus. Fix a smooth cutoff $0\le\chi\le1$ equal to one on $[0.45,1.1]$ and zero outside $(0.42,1.2)$. Set

$$
h_i=1-\prod_{j\ne i}\big(1-\chi(|q_i-q_j|)\big).
\tag{8}
$$

This weight equals one for every prepared particle at time zero. In either case put

$$
A=\frac1N\sum_i \zeta(z_i)h_i e^{\,i k\cdot r_i}.
$$

Divide the axial circle into $M=\lfloor W^{3/4}\rfloor$ equal intervals $I_j$. If $P_j$ is their population fraction, then on $U\le eN$,

$$
\sum_j P_j^2\le C/M.
\tag{9}
$$

Indeed each interval meets at most $CN/M$ small cubes from (3), each cube is counted at most twice, and Cauchy–Schwarz in each interval followed by (3) gives (9).

Let $A_j$ restrict the sum for $A$ to $I_j$, keeping denominator $N$. Take a periodic function $f_j(z)$ equal to one on $I_j$, zero outside it and its two neighbors, with values in $[0,1]$ and Lipschitz constant at most $CM/L$. Let $B_j$ insert the weight $f_j(z_i)$ in $A$. With $\widehat k=k/|k|$, differentiate in the volume-preserving shear direction

$$
D_j=\sum_i f_j(z_i)\widehat k\cdot\nabla_{r_i}.
$$

Only transverse coordinates are differentiated, so even the sharp cuts in $z$ cause no boundary term. In each interacting pair the difference in shear speeds is at most $CR M/L$. The Hessian of the smooth radial interaction is bounded. The pair count in (3) therefore gives the pointwise estimate

$$
|D_j^2 U|\le CN M^2/L^2.
\tag{10}
$$

For (8), differentiating the product and using that all factors have magnitude at most one also gives

$$
\frac1N\sum_i|D_j h_i|\le C M/L.
\tag{11}
$$

For $h_i=1$ this derivative vanishes. Differentiate $K^{\alpha+1}F$ along the shear and integrate over the torus. By (4), with expectations at equilibrium,

$$
\mathbb E\left[\frac{K}{\alpha+1}D_j F\right]=\mathbb E[F D_j U].
\tag{12}
$$

The positive part raised to $\alpha+1$ is continuously differentiable across $U=eN$. With $F=D_j U$, equations (10) and (12) yield

$$
\mathbb E|D_j U|^2\le C N M^2/L^2 .
\tag{13}
$$

With $F=A_j\overline A$, direct differentiation gives

$$
D_j F=i|k| A_j(\overline A-\overline B_j)+E_j ,
\qquad
|E_j|\le \frac1N\sum_{z_i\in I_j}|D_j h_i|
            +P_j\frac1N\sum_i|D_j h_i|.
$$

In summing the first term of this bound over $j$, each particle appears once. Every shear satisfies the same pairwise derivative bound $CM/L$ per neighbor in range. Hence $\sum_j|E_j|\le C M/L$. Also
$\sum_j |A_j\overline B_j|\le \sum_j P_j(P_{j-1}+P_j+P_{j+1})\le C/M$ by (9). Finally (13) and Cauchy–Schwarz imply

$$
\begin{aligned}
\sum_j\big|\mathbb E[A_j\overline A D_jU]\big|
&\le \frac{C\sqrt{N} M}{L}\sum_j\sqrt{\mathbb E P_j^2}\\
&\le \frac{C\sqrt{N} M}{L}.
\end{aligned}
$$

Summing (12) and using $K/(\alpha+1)\le C$ gives

$$
\mathbb E\left[\frac{K}{\alpha+1}|A|^2\right]
\le C\left(\frac1M+\frac{M\sqrt{N}}{|k|L}\right).
$$

By (7) the factor $K/(\alpha+1)$ is bounded below by a fixed positive constant outside an exponentially small event. Since $|k|\ge2\pi/W$ and $N=W^9$, $L=W^7$, we have proved

$$
\mathbb E_{\mu_W}|A|^2\le C W^{-3/4}.
\tag{14}
$$

This comparison uses no assumption about a spatially uniform phase, clustering of correlations, or ensemble equivalence.

## 4. Evolution and dephasing

First evolve each slab's particles as an isolated set on the same periodic box. Initially $U_a\le0$ in each slab. The energy bound (5) and stability give every particle in an isolated set the speed bound

$$
|p_i(t)|\le \sqrt{2(10^6+B)n}=C_* W^4 .
$$

Through time $T_W=W^{5/4}$ the axial separation of particles from distinct slabs is at least $g-2 C_* W^{21/4}>R$ for all sufficiently large $W$. This also holds across the periodic seam. Consequently the union of the isolated trajectories solves the full Hamiltonian equations through $T_W$. Uniqueness makes it the exact evolution. The argument is uniform in the directions of all relative mean velocities.

For each paired set $(a,b)$ use the variables $w=(v_a+v_b)/2$, $u=(v_a-v_b)/2$, and internal velocities $p_i-v_a$ or $p_i-v_b$. Its kinetic energy is the sum of the two internal kinetic energies plus $n(|w|^2+|u|^2)$. At fixed positions, internal velocities, all $w$ and all $|u|$, the directions of the $u$'s under $\nu_W$ are independent uniform directions on the two-sphere. Indeed the spherical shell measure and all conditioning events are invariant under independent rotations of the mutually orthogonal relative-mean subspaces. Even the zero total momentum condition depends only on the $w$'s. The product of uniform surface measures is the unique law invariant under these rotations, as seen by averaging any test function over each rotation group.

For the moment take $\zeta(z)=1$, allowing either choice of $h_i$. Galilean covariance of the isolated dynamics implies that the trajectories within one slab are those with its mean velocity removed, translated by $v_a t$ and with $v_a$ added to all momenta. The common translation preserves all pair distances. Since interactions and (8) have range at most $R$, a slab's contribution to $A$ normalized by its own population is therefore

$$
c_a(t)\exp(i t\,\widetilde k\cdot(w+u)),\qquad
\widetilde k=(k_x,k_y,0),
$$

where $|c_a(t)|\le1$ and $c_a(t)$ is fixed under the above conditioning. The other slab has the same form with $w-u$ and its own coefficient. The internal trajectories can be arbitrarily complicated.

For a uniform direction $\omega$ in three dimensions, its projection onto a fixed axis is uniform on $[-1,1]$, so

$$
\mathbb E\exp(i d\cdot |u|\omega)=
\frac{\sin(|d||u|)}{|d||u|}.
$$

At zero argument the value is one. Every pair's averaged contribution, defined as the half-sum of its two slab contributions, has magnitude at most one and conditional mean of magnitude at most $\min(1,2/(|k|t))$. The $W/2$ pair contributions are conditionally independent. Their mean, which is the full observable, has conditional variance at most $2/W$. Adding the squared conditional mean proves (1), also for the mark (8). No assumption of statistical independence of the internal slab states was used.

## 5. Resolved contrasts and time intervals

For any integer $j$, $d=(k_x,k_y,2\pi j/L)$ with $k\ne0$, and $\lambda\in\mathbb R^3$, define

$$
F_{d,\lambda,h}=\frac1N\sum_i h_i
  \exp\!\big(i d\cdot q_i+i\lambda\cdot p_i\big).
$$

At equilibrium the mean is zero by transverse translation. Its second moment is at most $2/N+C W^{-3/4}$. To see this, condition on $q$. In the squared modulus all off-diagonal terms acquire the same real factor $\gamma=\mathbb E[\exp(i\lambda\cdot(p_1-p_2))\mid q]$ by exchangeability, with $|\gamma|\le1$. The conditional second moment is

$$
\gamma\, |F_{d,0,h}|^2+(1-\gamma) N^{-2}\sum_i h_i^2 .
$$

Use (14) with $\zeta(z)=\exp(2\pi i j z/L)$. Dynamically, the Galilean phase in §4 changes from $t\widetilde k$ to $td+\lambda$, so

$$
\mathbb E_{\nu_W}|F_{d,\lambda,h}\circ\Phi_t|^2
\le \frac{2}{W}+\min\!\left(1,\frac{4}{|td+\lambda|^2}\right),
\qquad 0\le t\le T_W.
\tag{15}
$$

Thus every fixed velocity Fourier test and every fixed axial Fourier weight can be included in a relaxing transverse density contrast. For instance a fixed continuous function of $z/L$ can weight the density modes by trigonometric approximation. This probes macroscopic axial subregions. We make no claim here for modes with $k=0$.

**Persistence in time.** Fix a bound on $|d|+|\lambda|$. For any one such sequence of tests, with probability tending to one under $\nu_W$, simultaneously for $0\le t\le T_W$,

$$
|F_{d,\lambda,h}\circ\Phi_t|\le
\min\!\left(1,\frac{2}{|td+\lambda|}\right)+2W^{-1/4}.
\tag{16}
$$

Indeed, write $m(t)$ for the conditional mean given the data in §4. For a real random variable in $[-1,1]$ the log moment generating function of its centered version is at most $s^2/2$ at argument $s$, since its second derivative is the variance under exponential tilting and is at most one. Exponential Markov bounds on both signs of the real and imaginary parts of the mean of $W/2$ independent pair contributions therefore give

$$
\Pr_{\nu_W}\big\{|F_{d,\lambda,h}\circ\Phi_t-m(t)|>\delta\big\}
\le 4\exp(-W\delta^2/8)
$$

at each time. This bound is uniform in the conditioning data. The time derivative of $F_{d,\lambda,h}\circ\Phi_t$ is bounded by $C(1+\sqrt N)$. Indeed $\sum_i|\dot p_i|\le CN$ by the bounded pair force and (3), the mean speed is bounded by energy, and differentiation of (8) costs at most a constant times the maximum speed per pair within range. The conditional mean has the same Lipschitz bound. Take a time grid of mesh at most $W^{-6}$ and $\delta=W^{-1/4}$. Its size is polynomial in $W$, so the union bound tends to zero for failures. Interpolation costs $O(W^{-6}\sqrt N)=O(W^{-3/2})$. The conditional mean estimate from (15) before squaring proves (16).

In particular, for fixed-period modes the discrepancy is small throughout $[b_W,T_W]$ whenever $b_W\to\infty$ and the interval is nonempty. For whole-width modes use $[W b_W,T_W]$. For example, $b_W=W^{1/8}$ works in both. The same persistence for a continuous transverse profile test follows by taking finitely many harmonics at any prescribed approximation accuracy. This is a statement about typical trajectories on long intervals, stronger than cancellation of the ensemble mean or a long-time average. Reversibility is consistent with the argument, which works in either time direction from the prepared state.

**Simultaneous relaxation in axial bins.** Partition the $W/2$ consecutive slab pairs into $J=\lfloor W^{1/8}\rfloor$ consecutive groups whose numbers of pairs differ by at most one. For each group take the fixed spatial bin $B$ consisting of its entire slab intervals, including the parts of the gaps in those intervals. Define $F^B_{d,\lambda,h}$ by restricting the sum for $F_{d,\lambda,h}$ to particles *currently* inside $B$ and replacing $N$ by the bin volume $V_B$. Thus the measurement uses positions alone to determine membership. Each bin occupies a vanishing fraction of the total volume.

At equilibrium the indicator of $B$ can be inserted in $\zeta(z)$ in (14) and the conditional momentum argument applies unchanged. Since $N/V_B\le C J$, this gives

$$
\mathbb E_{\mu_W}\max_B |F^B_{d,\lambda,h}|^2
\le C J^3 W^{-3/4}\le C W^{-3/8}.
\tag{17}
$$

Dynamically no particle reaches a slab boundary through $T_W$, since $C_*W^{21/4}<g/2$. Every bin then contains exactly $V_B$ particles. The proof of (16) works within each bin using at least $c W/J$ independent pair contributions. Its failure probability at a grid time is bounded by $4\exp(-c W^{1/2}/J)$ with $\delta=W^{-1/4}$, still sufficient for a union bound over times and bins. For interpolation, dividing by $V_B$ increases the derivative estimate by at most $CJ$, and $J W^{-3/2}=o(W^{-1/4})$. Thus (16) holds simultaneously for all bins with probability tending to one. The two initial density biases hold in every bin. This shows relaxation throughout the box at a resolution finer than a fixed fraction of its length. Every bin still includes many slabs, so this conclusion does not imply relaxation within one slab.

## 6. What does not relax, and a variant with vanishing coherent energy

The motion responsible for dephasing comes from the preparation. The result requires no collisional mixing within a slab. The dynamical argument uses stability, finite range and Galilean covariance. It would also work with no interactions. Here attraction acts on an extensive set of pairs, and the equilibrium comparison is with the interacting measure. All the relaxing contrasts have a nonzero transverse wave vector.

There is an explicit obstruction to a stronger reading. Let $I_a^*$ denote the original spatial interval of slab $a$, including its share of the gaps. Measure

$$
V_{\rm coh}=\frac1W\sum_{a=1}^W
\left|\frac1n\sum_{i:\,z_i\in I_a^*}p_i\right|^2.
$$

Under $\nu_W$ each slab keeps its particles and its total momentum through $T_W$, so this is the average of $|v_a|^2$. The average in a pair is $|w|^2+|u|^2>1/4$. In contrast, at equilibrium the conditional momentum covariance is $2K/D$ times the orthogonal projection onto the allowed momentum space. Each of the three components of an interval momentum sum has conditional variance bounded by $2K/D$ times the interval population. Summing and using $2K/D\le C$ gives $\mathbb E_{\mu_W} V_{\rm coh}\le C/n$. Thus an order-one coherent energy per particle persists for the first preparation. We have no estimate of decay for a density mode measured in a single slab.

**Weaker boosts.** The same density relaxation in a joint limit can be obtained with $V_{\rm coh}\to0$. Put $\delta=W^{-1/8}$ and replace $|u|>1/2$ in (5) by $|u|>\delta/2$ and $|w|+|u|\le200\delta$. Keep all other requirements. These restrictions preserve independent rotation of the relative means. They ensure $V_{\rm coh}\le 40000\delta^2$ throughout the interval.

Here are details of the shell probability bound. Use the same positions as for (6). For independent standard Gaussian momenta before projection and rescaling, the within-slab residuals are independent of all slab means by orthogonality. The residuals are simultaneously within $1/50$ of the balanced $+e_y,-e_y$ targets with probability at least $\exp(-CN)$. Indeed this event contains the event that each original Gaussian is within $1/100$ of its target. Independently demand that each raw slab mean be within $\delta/100$ of the corresponding $+\delta e_x$ or $-\delta e_x$. Its Gaussian covariance is the identity divided by $n$. Integrating the minimum density over that ball gives probability at least $c(\sqrt{n}\delta)^3\exp(-Cn\delta^2)$ per slab. Since $\sqrt n\delta\to\infty$, the joint cost still leaves probability at least $\exp(-CN)$.

The optional subtraction of the total mean leaves the residuals unchanged and at most doubles the slab mean errors. Before radial rescaling, $|u|\ge0.98\delta$ and $|u|+|w|\le1.04\delta$. The full norm divided by $\sqrt N$ lies between $0.98$ and $\sqrt 2+0.04$ by orthogonality and the triangle inequality. Thus the multiplier lies between 1 and 162. Each resulting speed is below 250 and the residual kinetic and pair bounds still hold.

With this preparation (1) holds with $|k|t$ replaced by $\delta|k|t$. The same replacement of $|td+\lambda|$ by $\delta|td+\lambda|$ applies in (15) and (16), including the simultaneous-bin result. In particular all fixed-period and whole-width contrasts above relax throughout $[W^{19/16},W^{5/4}]$ for typical samples since $\delta W^{19/16}/W=W^{1/16}$. This variant concerns a joint limit. The first preparation gives the original iterated bounds.

## 7. Relation to the problem and the literature

[Simon, *Fifteen Problems in Mathematical Physics*, problem 2B, printed p. 428](https://math.caltech.edu/SimonPapers/R27.pdf#page=4), discusses the possibility of a dominant ergodic component and asks for an alternative mechanism. He cautions against letting a region relax by imposing equilibrium at infinity. Here every region is initially biased and the gas is closed. The dephasing operates by free translation of groups that interact internally but not with one another on the stated window, so it is not by itself a mechanism for approach to equilibrium of the interacting system. The bound follows the scheme of [De Bièvre and Parris](https://arxiv.org/abs/1701.00116) for a non-interacting gas on a torus, with independently boosted slabs in place of particles: decay of the mean through the Fourier transform of the velocity law, then concentration for individual samples over a sequence of times. The equilibrium estimate of §3 for the interacting microcanonical law is separate. The growing gaps make the relative boosts effective for the stated times. This choice of preparation and shape is important. In particular, whole-gas mixing after those regions meet is outside the result.

The [PC-629 entry](https://openrsi.foundation/openrsi-physics/#commons/p/PC-629) makes the alternative precise by allowing specified ensembles and observables. Its kinetic references describe a different limit. [Pulvirenti, Saffirio and Simonella, §8](https://arxiv.org/abs/1301.2514) address stable interactions in a short-time Boltzmann–Grad derivation. [Deng, Hani and Ma](https://arxiv.org/abs/2408.07818) and [Deng, Jiang and Wu](https://arxiv.org/abs/2611.20208) concern longer kinetic intervals for hard spheres and repulsive short-range potentials, respectively. For stable radial potentials including attraction, [OpenAI, Theorem A, p. 3](https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Boltzmann-Grad-limit-for-stable-radial-potentials-on-regular-kinetic-intervals-September-23-2026/paper.pdf) states a result on regular kinetic intervals with shrinking interaction range. No kinetic-limit theorem is used above.
