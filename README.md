# Finite-Variance Universality for the Typical Number of Nash Equilibria

**Work in progress.** This text is still being revised. The latest version is always in this repository: check here for updates.

Tohid Atashbar. Version 1.3, 18 December 2026. Not yet peer reviewed.
DOI: https://doi.org/10.5281/zenodo.25362771 (all versions). Version 1.3: https://doi.org/10.5281/zenodo.25400959 . Version 1.2: https://doi.org/10.5281/zenodo.25370595 . Version 1.1: https://doi.org/10.5281/zenodo.25365415 . Version 1.0: https://doi.org/10.5281/zenodo.25362772

Changes in version 1.3: the abstract, the related-work part of the introduction and the reference list name the sixth text of the series, "The Dimension Limit for the Number of Nash Equilibria in Gaussian Bimatrix Games" (version 1.0), and cite the current versions of the other texts: "The Typical Number of Nash Equilibria in Gaussian Bimatrix Games" (version 1.5), "Payoff Correlation and the Typical Number of Nash Equilibria" (version 1.4), "Concentration of the Number of Nash Equilibria in Gaussian Bimatrix Games Across the Full Correlation Range" (version 1.2) and "The Typical Number of Nash Equilibria in Gaussian Bimatrix Games at Correlation -9/20" (version 1.1). There is no change in the mathematics, the programs or the results.

Changes in version 1.2: the abstract, the related-work part of the introduction and the reference list name the fifth text of the series, "The Typical Number of Nash Equilibria in Gaussian Bimatrix Games at Correlation -9/20" (version 1.0), and cite "The Typical Number of Nash Equilibria in Gaussian Bimatrix Games" in version 1.4 and "Payoff Correlation and the Typical Number of Nash Equilibria" in version 1.3. There is no change in the mathematics, the programs or the results.

Changes in version 1.1: the abstract, the related-work part of the introduction and the reference list name the other three texts of the series with version and DOI: "The Typical Number of Nash Equilibria in Gaussian Bimatrix Games" (version 1.2), "Payoff Correlation and the Typical Number of Nash Equilibria" (version 1.1, now cited by its DOI instead of its GitHub address) and the new text "Concentration of the Number of Nash Equilibria in Gaussian Bimatrix Games Across the Full Correlation Range" (version 1.0). There is no change in the mathematics, the programs or the results.

## What this is

A paper (`paper/finite_variance_universality_nash_equilibria.pdf`, with its LaTeX source `paper/finite_variance_universality_nash_equilibria.tex`, one file with the reference list inside), the programs behind its computer-assisted lemma and its numerical checks, and their saved outputs.

- `paper/`: the paper and its source.
- `code/`: the programs (C++17 with GNU MPFR, and Python 3).
- `checks/`: the saved output of each program from the recorded run.
- `gaussian/`: the one output of the Gaussian paper that the checks read (`rs_root.txt`, unchanged), the SHA-256 values of the files of that paper's repository at version 1.1, and a script that reruns that paper's programs from a checkout of its repository.
- `quick.sh`, `replicate.sh`, `build.sh`: the quick check, the full numerical replay and the typesetting of the paper.

## What the paper proves

Let N_n count all exact pure and mixed Nash equilibria of an n by n bimatrix game whose 2n^2 payoffs are independent draws from a fixed absolutely continuous law F with mean zero and variance one. Statement numbers are those of version 1.3 (the same as in versions 1.0 to 1.2).

1. **Theorem 13 (recovery without a count hypothesis)** and **Corollary 2 (exact comparison for diffuse directions).** A two-sided comparison between (1/n) log N_n and a smoothed integral without tangent determinants, in normalized mean as the smoothing vanishes. It uses only a second moment beyond absolute continuity, requires no prior lower bound on the number of equilibria, and holds even when every higher absolute moment is infinite (with Theorem 3 on the tangent determinants, Lemma 16 on the truncated second-moment comparison and Proposition 15 on the upper tail). *Status: proved in the text; uses none of the Gaussian inputs.*
2. **Theorem 1 (finite-variance universality).** (1/n) log N_n converges to s_*, with 0.27724911574 < s_* < 0.27724911592, in probability, in every finite L^q and almost surely under any coupling across sizes; Pr{L_n > s_* + a} <= e^{-c_a n} and Pr{L_n < s_* - a} <= e^{-c'_a n^{1/17}} for large n. *Status: proved given results of the Gaussian paper (its Lemma 4, Theorems 5 and 6, its exterior bounds, the quadrature error bounds of its Sections 7.4-7.6, and Theorem 8 in the localized form given by its proof, Lemma 18 here) and the computer-assisted Lemma 21 of this paper, under the arithmetic model stated in Section 1.1.*
3. **Theorem 23 (selection).** If a game is drawn first and one of its equilibria is then chosen uniformly, the common support fraction tends to p_* = 0.30350612...; the joint empirical law of activity, strategy weights and scores converges to an explicit limit. *Status: as Theorem 1.*
4. **Lemma 21 (one pair of multipliers for every row threshold).** *Status: computer-assisted (Appendices A and B; programs below).*
5. Further results: Theorem 26 and Corollary 27 (deviation bounds), Corollary 28 (moments of the log count under a finite fourth moment), Proposition 24 and Corollary 25 (transport distances, under one-sided tail conditions), Corollary 29 (the lower and upper bounds can be transferred separately).

The constant s_* and the support fraction p_* are those of the Gaussian paper; McLennan and Berg (2005) reported the corresponding statistical-mechanics predictions (about 0.2773 and 30.35 percent) and stated that they should depend only on the first two moments of the payoff law.

## Related texts

- **The Typical Number of Nash Equilibria in Gaussian Bimatrix Games** (independent Gaussian payoffs; computer-assisted proof that the typical rate is s_*), version 1.5: https://github.com/tatashbar/typical-number-nash-equilibria-gaussian-games , DOI https://doi.org/10.5281/zenodo.25341317 (all versions).
- **Payoff Correlation and the Typical Number of Nash Equilibria** (Gaussian payoffs correlated within each cell; the typical rate for small correlations under the strict comparisons proved in the Gaussian paper), version 1.4: https://github.com/tatashbar/payoff-correlation-typical-number-nash-equilibria , DOI https://doi.org/10.5281/zenodo.25363143 (all versions).
- **Concentration of the Number of Nash Equilibria in Gaussian Bimatrix Games Across the Full Correlation Range** (Gaussian payoffs correlated within each cell; the normalized logarithm of the count concentrates around its mean uniformly over all correlations in [-1,1], including identical payoffs and zero sum; convergence of the means is not proved), version 1.2: https://github.com/tatashbar/concentration-number-nash-equilibria-gaussian-games , DOI https://doi.org/10.5281/zenodo.25365353 (all versions).
- **The Typical Number of Nash Equilibria in Gaussian Bimatrix Games at Correlation -9/20** (Gaussian payoffs of within-cell correlation -9/20; computer-assisted proof that (1/n) log N_n converges almost surely to a constant in (0.1981269210, 0.1981269238), and the same identification on an open interval of correlations about -9/20 whose length is not computed), version 1.1: https://github.com/tatashbar/typical-number-nash-equilibria-correlation-minus-9-20 , DOI https://doi.org/10.5281/zenodo.25370097 (all versions).
- **The Dimension Limit for the Number of Nash Equilibria in Gaussian Bimatrix Games** (Gaussian payoffs correlated within each cell; conditions that any failure of convergence of the means of (1/n) log N_n must satisfy; it does not prove convergence, and whether the limit exists at every correlation remains open), version 1.0: https://github.com/tatashbar/dimension-limit-nash-equilibria-gaussian-games , DOI https://doi.org/10.5281/zenodo.25400153 (all versions).

## Programs

Run every command from the top folder of the repository.

| Program | What it checks | Kind | Statement it supports |
|---|---|---|---|
| `code/local_shared.cpp` | strict concavity of the common-multiplier bound on the cube of radius 0.002 around the stationary point, by interval Hessians (largest pivots -0.0922 and -0.0832) | interval arithmetic with GNU MPFR, a priori quadrature error bound | Lemma 21, Appendix A |
| `code/cover.cpp` with `code/upperquad.hpp` | the cover of the remaining domain for every real threshold: outer run 2,237 vertices, 55,297 integrals, largest upper bound 0.138624545432996; inner run 294 vertices, 11,574 integrals, 0.138624544569474; both below 0.13862455786 | interval arithmetic for the deterministic terms, the tails and the interpolation; binary64 quadrature sums with the a priori error budget of Section 7.6 of the Gaussian paper | Lemma 21, Appendix B |
| `code/check_tail_constants.py` | the rational constants of the two tails in Appendix B | exact rational arithmetic (a proof of these inequalities) | Appendix B |
| `code/check_summaries.py` | that the decimal inputs in the C++ programs contain the printed root enclosures of the Gaussian paper (`gaussian/rs_root.txt`); slopes, pivots, cover counters and margins | exact arithmetic on printed text (a cross-check) | Appendices A and B |
| `code/two_actions.py` | the two-action identity between the direct and determinant-weighted formulas | floating point (a test) | Section 13 |
| `code/row_checks.py`, `code/columns.py` | finite rational instances of three reductions and of column completion | exact, finite instances (tests) | Section 13 |
| `code/tail_checks.py` | the table of Q(B) = E[X^2 1{abs(X) > B}] for six fixed laws | mpmath at 55 digits (diagnostics) | Section 13 |

`upperquad.hpp` is the file of the Gaussian paper with one change, its threshold guard (from [0.25, 2.15] to [-16, 128]); `gl.hpp` and `field.hpp` are unchanged, and `quick.sh` checks this against the recorded SHA-256 values. `local_shared.cpp` adapts `local.cpp` and `cover.cpp` adapts `verify.cpp` of the Gaussian paper.

**Requirements.** Run the commands on 64-bit x86 GNU/Linux with Bash, coreutils, Python 3.8 or later, g++ with C++17 and OpenMP, and the GNU MPFR runtime library libmpfr.so.6. The only third-party Python package is mpmath 1.3.0 ([requirements.txt](requirements.txt)). Install it into the interpreter that `python3` starts (system installation or an activated virtual environment): the scripts run Python in isolated mode, which ignores user-site packages and PYTHONPATH. On Windows, install WSL with a Debian distribution and run the commands there for the full replay.

**Quick check** (about ten seconds): verifies the SHA-256 manifest, checks that `code/gl.hpp`, `code/field.hpp` and `gaussian/rs_root.txt` are the files of the Gaussian v1.1 repository, and reruns the six Python programs against their saved outputs.

```bash
bash quick.sh
```

The comparisons are byte for byte after removing CR line ends (Windows Python writes CR LF; with that, the quick check also runs under Git Bash with Windows Python). The last column of `checks/two_actions.txt` reports floating-point differences of order 1e-14 that depend on the C library; if only that column differs, `quick.sh` compares the first five columns and says so. By hand: `python3 -I -B code/two_actions.py | cut -c1-56 | cmp - <(cut -c1-56 checks/two_actions.txt)` (add `tr -d '\r' |` before `cut` under Git Bash).

**Full replay**: runs the quick check, then rebuilds and reruns `local_shared.cpp` and both covers of `cover.cpp` and compares the printed results with `checks/`. With a checkout of the Gaussian repository at tag v1.1 as second argument it also verifies that checkout against the recorded SHA-256 values, checks the arithmetic environment (`gaussian/fp_check.cpp`) and reruns the programs of the Gaussian paper, comparing each output byte for byte.

```bash
bash replicate.sh                       # this paper's programs
git clone --branch v1.1 https://github.com/tatashbar/typical-number-nash-equilibria-gaussian-games gaussian-v1.1
bash replicate.sh "$(mktemp -u)" gaussian-v1.1   # also the Gaussian programs
```

The output goes to a new directory (a temporary one, or the first argument). Thread count: `OMP_NUM_THREADS` (default 6); compiler: `CXX`; MPFR: `MPFR_LIBS` (default `-l:libmpfr.so.6`; with development libraries `export MPFR_LIBS="-lmpfr -lgmp"`). The C++ checks use `-fno-fast-math -ffp-contract=off`; do not add `-ffast-math` or `-Ofast`. Times: the full replay took about five minutes with six threads in the recorded run, the Gaussian replay alone about two and a half minutes.

Recorded run: x86-64 Linux, Python 3.12, g++ 14.2.0 with C++17 and OpenMP, six threads, GNU MPFR 4.2.2. The certificates are the outputs of that run, in `checks/`. A rerun on Windows 11 with Microsoft Visual C++ 2022 and a stand-in for MPFR reproduced every printed number of `checks/` (apart from interval widths at the level of 1e-15); such a rerun shows reproducibility, not a certificate, since the C runtime carries no accuracy guarantee and its `long double` has only 53 bits. `checks/replay.log` is the log of a second, earlier complete run of the new checks, made by an earlier version of `code/replay.sh` (its first line differs from what the present script prints); `check_summaries.py` uses only its two `vertices` lines.

**Rebuild the PDF**: `bash build.sh` runs pdfLaTeX three times in a new directory and checks the log for undefined references and overfull boxes. It needs only standard packages (amsmath, amssymb, amsthm, booktabs, array, geometry, hyperref, lmodern); no bibliography program is needed.

## Limits

- Two players, n actions each, independent payoffs from one fixed absolutely continuous law of mean zero and variance one. Purely singular atomless laws, infinite variance and payoffs correlated within a cell are outside the result; the full quadratic transport assertion for every finite-variance law is open.
- The identification of the limit rests on the Gaussian paper, which has not yet been peer reviewed, and on the computer-assisted Lemma 21. The computer-assisted steps hold under the arithmetic model stated in Section 1.1 (IEEE binary64 with rounding to nearest, gradual underflow, correctly rounded square roots, no contraction or reassociation, long double with at least 64 significand bits, directed MPFR endpoints); they are not formal proofs, and the programs do not check the probabilistic arguments, the symbolic reductions or the error proofs.
- The margin of the common-multiplier covers is small (largest bounds 0.138624545432996 and 0.138624544569474, against 0.13862455786).
- No rate of convergence is claimed; the power 1/17 in the lower deviation bound is not claimed to be optimal. The proof is not machine-checked in full.
- The results have not yet been peer reviewed.

## How to cite

Atashbar, T. (2026). *Finite-Variance Universality for the Typical Number of Nash Equilibria.* Version 1.3, 18 December 2026. https://doi.org/10.5281/zenodo.25362771 (all versions); https://github.com/tatashbar/finite-variance-universality-nash-equilibria. See `CITATION.cff`.

## How this work was carried out

The modeling work in this paper was carried out by the author with the use of two AI systems, Astra 6.3 (OpenAI) and Claude Fable 5.2 (Anthropic), along with his own AI modeling tool, Economic Modeling Studio ("The Studio"), https://github.com/tatashbar/Economic-Modeling-Studio, under the author's direction and step-by-step guidance. See the section of that name in the paper. The author has read the statements of the results and followed the overall structure of the proofs, but has not checked every argument line by line. The line-by-line verification was delegated to a second AI system, Claude Fable 5.2, which checked the arguments separately and corrected them where needed. The author is responsible for the content and for any errors.

The views expressed are those of the author and do not necessarily represent the views of the IMF, its Executive Board, or IMF management.

## Licence

Paper, saved outputs and text: CC BY 4.0. Programs: MIT License. See `LICENSE`.

> This repository is part of the **experiments** I run in [my AI Studio](https://github.com/tatashbar/Economic-Modeling-Studio) using different AI models. I choose each problem, propose an approach, and guide the work step by step. I follow the main reasoning and decide whether to accept it, reject it, or suggest an alternative. I generally review the text and code at a high level, looking more closely when needed. So if you ask me about a specific detail later, I'll probably need to revisit it to refresh my memory. Any errors are mine. The results have not yet been peer reviewed.
