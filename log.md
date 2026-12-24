# PC-629 work log

All dates and times are UTC on 24 December 2026. Public sources and commands only. Paths starting with `catalog/` denote the downloaded Physics Commons data, with the GitHub issues merged into `issues.jsonl`.

## 09:05

Used `cat` on the Commons instructions and an earlier idea note about orbital dephasing in isolated dimers. Used Python `json.load` to select problem 629 from `catalog/commons_founding.json` and filter `catalog/commons_contributions.json` for solutions. There were zero accepted solutions. The article is expert-reviewed, with no checker. The statement offers an alternative for specified ensembles and observables at fixed density. One candidate is to use a continuous distribution of independent boosts in many growing subsystems to dephase density modes. The main obstacles are a controlled Hamiltonian boundary error and comparison with true equilibrium.

## 09:06–09:08

Searched all issue text for `PC[- ]0*629` and the title. The sole match was [#4648](https://github.com/OpenRSI-Foundation/physics-commons/issues/4648), a request for a citation. Read the [public page](https://openrsi.foundation/openrsi-physics/#commons/p/PC-629) and [entry data](https://openrsi.foundation/openrsi-physics/data/commons/p/31.json), including the statement. Read the listed [Simon problems table](https://en.wikipedia.org/w/index.php?title=Simon_problems), 1984 item 2(b), and opened the related arXiv records [1301.2514](https://arxiv.org/abs/1301.2514), [2408.07818](https://arxiv.org/abs/2408.07818) and [2611.20208](https://arxiv.org/abs/2611.20208). The raw PDF link failed in the web viewer. With `pdftotext` unavailable, used `curl -fsSL`, temporary `python3 -m pip install --target tmp/pdf_lib pypdf` and `PdfReader` on the [stable radial potentials preprint](https://raw.githubusercontent.com/openai/math/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/The-Boltzmann-Grad-limit-for-stable-radial-potentials-on-regular-kinetic-intervals-September-23-2026/paper.pdf) (69 pages, read Theorem A p. 3 and definitions on pp. 7–8) and the 2014 paper (71 pages). These concern Boltzmann–Grad scaling.

Cubic blocks presented a difficulty. The directly available energy estimate gives displacement of order at most the square root of the block population times elapsed time. In elongated slabs of transverse area W² and axial length W⁴ this is O(W³ t), leaving space for vanishing-volume gaps through growing times. For equilibrium concentration considered a canonical high-temperature argument, choosing frequencies by averaging, and using the second derivative of density. An elementary shear achieves concentration for the density itself. Translate in x according to a smooth function of z/L. The second variation of U is O(N/L²) by the pair-count estimate. Integrating by parts with an extra kinetic-energy factor bounds the force variance. This decorrelates separated axial strips when sqrt(N)/L goes to zero.

Web queries included “Barry Simon 1984 problems mathematical physics approach to equilibrium Wightman soft cores PDF”, “finite density Hamiltonian gas approach equilibrium attractive potential classical ergodicity Simon Wightman bulk nonequilibrium”, “classical gas Galilean boost dephasing long time approach to equilibrium density modes” and “Wightman Simon problem 2b 1984 approach to equilibrium gas PC-629”. Found [Simon's original article](https://math.caltech.edu/SimonPapers/R27.pdf), p. 428. Its objection to equilibration coming from a reservoir at infinity motivates bias throughout every slab.

## 09:09–09:11

`gh issue list --repo OpenRSI-Foundation/physics-commons --state all --search '"PC-629"' --json number,title,state` returned only the closed citation challenge. Confirmed §8 of Pulvirenti, Saffirio and Simonella, printed p. 56. The Caltech URL with `www` failed certificate validation. Fetched [the scan](https://math.caltech.edu/SimonPapers/R27.pdf) with `curl -fsSL` from the working Caltech hostname, used temporary PyMuPDF to render scan pages 1 and 4, and checked the article title and problem 2B on printed p. 428. Further web and arXiv searches included “approach to equilibrium problem 2B Barry Simon classical gas”, “arXiv 2025 2026 mathematical classical mechanics Hamiltonian gas genuine derivation equilibration positive density”, “phase mixing Galilean hard spheres gas”, “classical Hamiltonian gas density relaxation finite density particle systems Newtonian dynamics” and “dephasing Galilean symmetry phase mixing thermodynamic limit interacting classical gases”. No prior solution to this specified alternative surfaced in these searches. They cannot establish exhaustive priority.

Increased the slab length to W⁶ and chose W slabs. With gas density 1 this gives n = W⁸ per slab and N = W⁹ overall. A W^(11/2) gap permits a W^(5/4) time window, longer than the W scale of whole-width transport. Use differences of slab mean velocities in pairs to allow the exact total-momentum constraint. A shell-volume lower bound follows from perturbed grids and projected Gaussian directions. A one-cut-per-strip integration by parts followed by Cauchy–Schwarz improves the equilibrium error to O(W^(−3/4)) uniformly in transverse harmonics. Velocity Fourier factors can be included by conditional exchangeability at equilibrium. A smooth indicator of occupation of the attractive region has a controlled shear derivative.

## 09:11–09:14

Wrote the construction, preparation, exact comparison and dynamics in proof.md. Chose the smooth range-3/2 potential with a positive compact core. The counting proof gives U ≥ 7000 times the sum of squared occupancies minus 12500 N. For the position volume witness the grid spacings are 1/2, 1 and 1−W^(−1/2). For the velocity volume witness use targets with opposite pair means along x and opposite internal deviations along y, then project and normalize. The angular variables remain uniform when conditioning on the actual event. Added a short-time lower bound on the number of active attractive edges. The conditional exponential moment argument gives a uniform time estimate by a polynomial grid. The proof uses no computational theorem or simulation.

## 09:14–09:16

Read back the proof and added a simultaneous-bin corollary with J = floor(W^(1/8)). An equilibrium union bound costs a factor J³ and still gives O(W^(−3/8)). In the preparation each bin contains at least a constant times W/J independent relative directions conditional on the remaining data. A bin's spatial membership stays unchanged over the whole time window.

Ran the optional standard-library audit with `python3 -I check.py`. Output was

    Same-cell lower bound 24999, candidate cells 9261
    Grid, kinetic spread and pair energy bounds passed
    Separation exponent margin 1/4, equilibrium exponent -3/4
    Simultaneous-bin equilibrium exponent -3/8
    Spherical phase average passed at five arguments

Pandoc's native output parsed 35 displays and 255 inline mathematical expressions with no unmatched dollar signs. Generated the PDF using the README command. XeLaTeX emitted no warnings. Rendered all nine pages with PyMuPDF and inspected them, including equation numbering and page boundaries. The test script is an auxiliary check only. PC-629 has no formal verifier.

## 09:17

Repeated the arithmetic audit successfully. Used Python and PyMuPDF to verify the nine pages, the public PDF hyperlinks and the local Markdown links, and checked the distributable files for private paths. Removed temporary PDF downloads, dependency copies and rendered review pages. No submission or publication was made.

## 09:20–09:22

The distinction between transverse density and the conserved slab momenta led to a second preparation. The microcanonical covariance bounds the slab momentum statistic by O(1/n) in expectation while the first preparation keeps it above 1/4. Reduced the relative mean speeds to order W^(-1/8) and used independence of Gaussian slab means and residuals to preserve the exponential volume bound. This gives dephasing with vanishing coherent energy in a joint limit. Added the zero-argument convention and clarified the range of W. Added checks for the weaker boosts and reran python3 -I check.py including the new exponent margin 1/16. Rebuilt the manuscript with Pandoc, pdfLaTeX and ReportLab.


## 24 December 2026, 11:26 UTC

Re-read the [intake review](https://github.com/OpenRSI-Foundation/physics-commons/issues/6399#issuecomment-8030035305). Reclassified this construction as a partial result in the abstract and README. The non-interaction interval is essential to the dynamical bound. The gaps and relative bulk velocities persist and within-slab equilibration is uncontrolled. The estimates and code are unchanged.

## 24 December 2026, 19:50 UTC

A review of this revision in Claude Code (Claude Fable 5.2) found that the revised issue text cited bound (1) without stating it. Restored the bound, the preparation and the condition of sufficiently large $W$ in the Result. Wrote that the within-slab bias may persist, since the proof shows neither its decay nor its persistence. Stated that the dynamical statements need $W$ above about $7\times10^{13}$ with the constants of §4. Opened De Bièvre and Parris ([arXiv:1701.00116](https://arxiv.org/abs/1701.00116), Lemma 3.1 and Theorem 4.1) and added the comparison to §7. The estimates and code are unchanged.
