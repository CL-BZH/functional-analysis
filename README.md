# Functional Analysis

A course in functional analysis, at the level of the last undergraduate
year or the first graduate year, written to be read alongside three
textbooks:

- **Sasane**, *A Friendly Approach to Functional Analysis* — a gentle
  introduction with complete solutions, which treats calculus in normed
  spaces and ends with a glimpse of distributions;
- **Bowers & Kalton**, *An Introductory Course in Functional Analysis* —
  the classical theory: Hahn–Banach, the consequences of completeness and
  of convexity, weak topologies, Fredholm theory, Banach algebras;
- **Jacob & Evans**, *A Course in Analysis, Vol. V: Functional Analysis,
  Some Operator Theory, Theory of Distributions* — the complete reference,
  for what the other two leave out.

Part IV also follows Sasane's lecture notes *Optimisation in Function
Spaces* (LSE, MA305), and the chapters on kernels (9 and 12) follow
Suzuki, *Kernel Methods for Machine Learning with Math and Python*, and
Schölkopf & Smola, *Learning with Kernels*.

The repository holds the same three kinds of documents as the other books
of the series.

- **The book** (`book/`) explains each topic once. Each chapter ends with a
  box giving the matching sections of the textbooks, and with exercises;
  the solutions are in a separate volume.
- **The reading guides** (`guides/`), one to Sasane and one to Bowers &
  Kalton. A guide does not explain the theory again. For each chapter of
  its textbook it says where the material is in the book, what the author
  does differently and what to watch for, and it deals with the textbook's
  exercises. Sasane solves all of his own exercises, so that guide points to
  his solutions; Bowers & Kalton give hints only, so that guide solves
  their exercises in full.
- **The Essentials** (`book/essentials.tex`), a revision volume: for each
  chapter of the book, the definitions, statements, methods, proofs worth
  knowing, classic examples, pitfalls and typical exercises, ranked by
  stars (0 to 3), without the full proofs. Every box can be read on its
  own; its corner gives the number and page of the result in the book.

**Prerequisites.** The book builds on two others of the series and cites
their results instead of proving them again:

- [*Topology*](https://github.com/CL-BZH/topology): metric and topological
  spaces, completeness and Baire's theorem, compactness, nets, Tychonoff's
  theorem, Zorn's lemma, Arzelà–Ascoli and Stone–Weierstrass;
- [*Measure theory*](https://github.com/CL-BZH/measure-theory): the
  Lebesgue integral and the spaces $L^p$.

**Status: drafted and independently checked.** All chapters, the
solutions and both reading guides are written, and an independent check
(separate from the writing) has been made and its corrections applied;
they have not yet been checked by the author. The status
column below says, for each chapter, whether it is *planned*, *drafted*
(written, not yet checked) or *reviewed* (checked by the author).

The PDFs are rebuilt by GitHub Actions on every push to `main`:

- [the book](https://github.com/CL-BZH/functional-analysis/releases/download/latest/Functional_Analysis.pdf)
- [solutions to the exercises](https://github.com/CL-BZH/functional-analysis/releases/download/latest/Functional_Analysis_Solutions.pdf)
- [the Essentials](https://github.com/CL-BZH/functional-analysis/releases/download/latest/Functional_Analysis_Essentials.pdf) (revision volume)
- [reading guide to Sasane](https://github.com/CL-BZH/functional-analysis/releases/download/latest/Guide_Sasane.pdf)
- [reading guide to Bowers & Kalton](https://github.com/CL-BZH/functional-analysis/releases/download/latest/Guide_Bowers_Kalton.pdf)

## Contents and concordance

Sections of Sasane and of Bowers & Kalton, chapters of Jacob & Evans
(Volume V), and, in the last column, chapters of Sasane's MA305 notes and
sections of the kernel books.
A dash means that the textbook does not treat the topic; (\*) marks
sections that Sasane flags as optional.

| | Chapter | Status | Sasane | Bowers & Kalton | Jacob & Evans | Other |
|---|---|---|---|---|---|---|
| | **Part I — Banach Spaces and Operators** | | | | | |
| 1 | Normed and Banach Spaces | drafted | 1.1–1.5 | 1, 2.1–2.3 | 2, 3 | — |
| 2 | Bounded Linear Operators | drafted | 2.1–2.4 | 1 | 4 | — |
| 3 | The Hahn–Banach Theorems and Duality | drafted | 2.7 (\*) | 3.1–3.8 | 5 | — |
| 4 | Consequences of Completeness | drafted | 2.5 (\*) | 4.1–4.4 | 6 | — |
| 5 | Weak Topologies and Convexity | drafted | — | 5.1–5.8 | 12, 13 | — |
| | **Part II — Hilbert Spaces** | | | | | |
| 6 | Inner Products and Orthogonal Projections | drafted | 4.1–4.3, 4.5 | 7.1 | 8 | — |
| 7 | Orthonormal Bases and Fourier Series | drafted | 4.4 | 7.1 | 8 | — |
| 8 | Operators on Hilbert Spaces | drafted | 4.6–4.7 | 7.2 | 8 | — |
| 9 | Reproducing Kernel Hilbert Spaces | drafted | — | — | — | Suzuki 1, 3.1, 4.1–4.3, 4.5; Schölkopf & Smola 2, 4.1–4.2, 7 |
| | **Part III — Spectral Theory** | | | | | |
| 10 | Spectrum and Banach Algebras | drafted | 2.6 | 8.1–8.3 | 10 | — |
| 11 | Compact Operators and Fredholm Theory | drafted | 5.1–5.3 | 6.1–6.2, 8 (Fredholm alternative) | 7 | — |
| 12 | The Spectral Theorem for Compact Self-adjoint Operators | drafted | 5.4 (\*) | 7.3 | 8, 11 | Suzuki 3.3, 4.2, 6.4 |
| 13 | Integral and Differential Equations | drafted | — | 7.4 | 15, 18 | — |
| | **Part IV — Calculus and Optimisation** | | | | | |
| 14 | Differentiation in Normed Spaces | drafted | 3.1 | — | — | MA305 1 |
| 15 | Optimisation in Function Spaces | drafted | 3.2–3.4 | 5.6 (Mazur) | — | MA305 2; Schölkopf & Smola 6 |
| 16 | Optimal Control | drafted | — | — | — | MA305 3–5 |
| | **Part V — Towards Distributions** | | | | | |
| 17 | A First Look at Distributions | drafted | 6.1–6.5 | — | 22–25 | — |
| | **Appendix** | | | | | |
| A | Results Used from Topology and Measure Theory | drafted | Lebesgue integral appendix | Appendices A–B | Appendices I–III | — |

## What each chapter contains

**Part I.**

1. Norms, Banach spaces, the series criterion for completeness; the spaces
   $\ell^p$, $c_0$, $C(K)$, $L^p$ and the Hölder and Minkowski inequalities;
   subspaces, quotients and products; finite-dimensional spaces (recalled
   from *Topology*).
2. The space $\mathcal L(X,Y)$ and the operator norm; the Neumann series and
   invertibility; shifts, multiplication and integral operators.
3. The extension theorem by Zorn's lemma; duals of $\ell^p$, $c_0$ and
   $C(K)$; the bidual and reflexivity; adjoint operators; Banach limits.
4. Uniform boundedness, open mapping, closed graph and bounded inverse,
   building on Baire's theorem from *Topology*; divergent Fourier series;
   operators with closed range.
5. The geometric Hahn–Banach theorem and separation of convex sets in
   normed spaces; weak and weak\* topologies; Mazur; Banach–Alaoglu (by
   Tychonoff); weak compactness in reflexive spaces and existence of
   minimizers; extreme points and Krein–Milman (stated).

**Part II.**

6. Inner products, Cauchy–Schwarz, the parallelogram law; the projection
   theorem and best approximation; least squares and the Moore–Penrose
   pseudoinverse; the Riesz–Fréchet representation theorem.
7. Bessel and Parseval; Gram–Schmidt; every separable Hilbert space is
   $\ell^2$; trigonometric and Legendre bases.
8. Adjoint, self-adjoint, normal, unitary and positive operators;
   orthogonal projections; a glimpse of quantum mechanics.
9. Positive definite kernels, the Moore–Aronszajn theorem, the representer
   theorem, kernel ridge regression and support vector machines; kernel
   mean embeddings of distributions; Bochner's theorem and random
   features.

**Part III.**

10. Spectrum and resolvent; the spectral radius formula; Gelfand–Mazur;
    commutative Banach algebras and the Wiener algebra.
11. Compact operators as limits of finite-rank operators; the
    Riesz–Schauder theory; the Fredholm alternative and a rank–nullity
    theorem.
12. The spectral theorem for compact self-adjoint operators; Hilbert–Schmidt
    operators; Mercer's theorem; the singular value decomposition of a
    compact operator; kernel PCA.
13. Integral equations with symmetric kernels; Green's functions;
    Sturm–Liouville problems; weak solutions and the Lax–Milgram theorem.

**Part IV.**

14. Fréchet and Gateaux derivatives; the chain rule (and backpropagation as
    its reverse-mode evaluation); the mean value inequality; higher
    derivatives; the inverse and implicit function theorems.
15. Necessary conditions for extrema; convexity; existence of minimizers by
    weak compactness and lower semicontinuity; the Euler–Lagrange equation;
    gradient descent in Hilbert space.
16. Controllability; the Pontryagin maximum principle and the adjoint
    method; dynamic programming and its links with reinforcement learning.

**Part V.**

17. Test functions and distributions; distributional derivatives; weak
    solutions; tempered distributions and the Fourier transform. This
    chapter leads to the book of the series on distribution theory.

## Layout

```
book/
  main.tex            the book
  chapters.tex        one \include per chapter (generated)
  chapters/           one file per chapter
  solutions.tex       the solutions volume
  solutions/          one file of solutions per chapter
  essentials.tex      the Essentials volume (reads numbers from main.aux)
  essentials/         one file of Essentials per chapter
guides/               the reading guides (see guides/README.md)
tex/                  packages and macros shared by all documents
tools/
  make_placeholders.py  the plan of the book; writes the files of the
                        chapters that are not written yet
STYLE.md              conventions
```

Build with `make` in `book/` (and `make solutions` for the solutions,
`make essentials` for the Essentials), and
with `make` in each folder of `guides/`.

## Conventions

The same as the other books of the series: LaTeX with the shared macro
files, chapters ending with a sources box, a summary and exercises, full
solutions in a separate volume, and boxes linking the mathematics to
machine learning.
