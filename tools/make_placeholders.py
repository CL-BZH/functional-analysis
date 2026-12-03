"""Write the placeholder files of the chapters that are not drafted yet.

Each placeholder has the chapter title, its label, a subtitle, the planned
contents and the matching parts of the textbooks (Sasane, Bowers & Kalton,
Jacob & Evans, and the other sources of some chapters), and an empty
solutions file for the solutions volume.  A file is only written if it does
not exist, so drafted chapters and their solutions are never overwritten.
Run from the repository root:  python3 tools/make_placeholders.py
"""
import textwrap
from pathlib import Path

# (number, part, slug, title, subtitle, planned contents,
#  Sasane, Bowers & Kalton, Jacob & Evans, other sources)
# The number 0 marks an appendix: its file is named A-<slug>.tex.
CHAPTERS = [
    # ----------------------------------------------------------- Part I
    (1, "Banach Spaces and Operators", "normed-spaces",
     "Normed and Banach Spaces",
     "Vector spaces with a length",
     ["norms and the metric they define; Banach spaces",
      "the series criterion for completeness",
      "the spaces $\\ell^p$, $c_0$, $c$, $C(K)$, $L^p$; the H\\\"older and "
      "Minkowski inequalities",
      "subspaces, quotients and products",
      "finite-dimensional spaces; Riesz's lemma (from Topology)",
      "separability"],
     "1.1--1.5", "1, 2.1--2.3", "2, 3", "---"),
    (2, None, "operators", "Bounded Linear Operators",
     "Linear maps that do not blow up",
     ["continuity and boundedness of linear maps; the operator norm",
      "the Banach space $\\mathcal L(X,Y)$",
      "examples: shifts, multiplication, integral and differential "
      "operators",
      "composition; the Neumann series and invertible operators",
      "isomorphisms and isometries"],
     "2.1--2.4", "1", "4", "---"),
    (3, None, "hahn-banach", "The Hahn--Banach Theorems and Duality",
     "Enough continuous linear functionals",
     ["sublinear functionals; the extension theorem by Zorn's lemma",
      "consequences: norming functionals, separation of points",
      "the duals of $\\ell^p$, $c_0$ and $L^p$; the dual of $C(K)$ "
      "(Riesz--Markov, quoted)",
      "the bidual and reflexive spaces",
      "adjoint operators; annihilators; duals of subspaces and quotients",
      "Banach limits"],
     "2.7", "3.1--3.8", "5", "---"),
    (4, None, "completeness-consequences", "Consequences of Completeness",
     "Baire's theorem at work",
     ["the uniform boundedness principle (from Topology) and "
      "Banach--Steinhaus",
      "divergent Fourier series",
      "the open mapping theorem and the bounded inverse theorem",
      "the closed graph theorem",
      "complemented subspaces and projections"],
     "2.5", "4.1--4.4", "6", "---"),
    (5, None, "weak-topologies", "Weak Topologies and Convexity",
     "Coarser topologies with more compact sets",
     ["topological vector spaces and seminorms; locally convex spaces",
      "the geometric Hahn--Banach theorem; separation of convex sets",
      "weak and weak$^*$ topologies",
      "Banach--Alaoglu (by Tychonoff), Goldstine, Mazur",
      "extreme points and the Krein--Milman theorem"],
     "---", "5.1--5.8", "12, 13", "---"),
    # ---------------------------------------------------------- Part II
    (6, "Hilbert Spaces", "inner-products",
     "Inner Products and Orthogonal Projections",
     "Geometry with angles",
     ["inner products; Cauchy--Schwarz; the parallelogram law",
      "Hilbert spaces; orthogonality",
      "the projection theorem and best approximation",
      "least squares and the Moore--Penrose pseudoinverse",
      "the Riesz--Fr\\'echet representation theorem"],
     "4.1--4.3, 4.5", "7.1", "8", "Suzuki 2.2--2.4"),
    (7, None, "orthonormal-bases", "Orthonormal Bases and Fourier Series",
     "Coordinates in infinite dimension",
     ["orthonormal families; Bessel's inequality; Parseval's identity",
      "Gram--Schmidt; every separable Hilbert space is $\\ell^2$",
      "trigonometric, Legendre and Haar bases",
      "generalized Fourier series"],
     "4.4", "7.1", "8", "---"),
    (8, None, "hilbert-operators", "Operators on Hilbert Spaces",
     "Adjoints and their consequences",
     ["the Hilbert adjoint",
      "self-adjoint, normal, unitary and positive operators",
      "orthogonal projections as operators",
      "an excursion in quantum mechanics"],
     "4.6--4.7", "7.2", "8", "Suzuki 2.5"),
    (9, None, "rkhs", "Reproducing Kernel Hilbert Spaces",
     "Hilbert spaces of functions with continuous evaluations",
     ["positive definite kernels; examples and constructions",
      "reproducing kernels; the Moore--Aronszajn theorem",
      "feature maps and the kernel trick",
      "the representer theorem; kernel ridge regression",
      "support vector machines; Bochner's theorem and random features"],
     "---", "---", "---",
     "Suzuki 1, 3.1, 4.1--4.3, 4.5; Sch\\\"olkopf \\& Smola 2, 4.1--4.2, 7"),
    # --------------------------------------------------------- Part III
    (10, "Spectral Theory", "spectrum", "Spectrum and Banach Algebras",
     "Where an operator fails to be invertible",
     ["spectrum and resolvent of an operator; compactness of the "
      "spectrum",
      "Banach algebras; the spectral radius formula",
      "the Gelfand--Mazur theorem",
      "commutative Banach algebras; the Wiener algebra"],
     "2.6", "8.1--8.3", "10", "---"),
    (11, None, "compact-operators", "Compact Operators and Fredholm Theory",
     "Operators that behave like matrices",
     ["compact operators; limits of finite-rank operators",
      "the Riesz--Schauder theory of the spectrum",
      "the Fredholm alternative; a rank--nullity theorem"],
     "5.1--5.3", "6.1--6.2, 8 (Fredholm alternative)", "7", "Suzuki 2.6"),
    (12, None, "spectral-theorem",
     "The Spectral Theorem for Compact Self-adjoint Operators",
     "Diagonalizing in infinite dimension",
     ["the spectral theorem for compact self-adjoint operators",
      "Hilbert--Schmidt operators",
      "the singular value decomposition of a compact operator",
      "Mercer's theorem; kernel PCA; the Karhunen--Lo\\`eve expansion"],
     "5.4", "7.3", "8, 11", "Suzuki 3.3, 4.2, 6.4"),
    (13, None, "integral-equations", "Integral and Differential Equations",
     "Fredholm and Sturm--Liouville",
     ["Fredholm integral equations of the second kind",
      "Sturm--Liouville problems and their eigenfunction expansions"],
     "---", "7.4", "15, 18", "---"),
    # ---------------------------------------------------------- Part IV
    (14, "Calculus and Optimisation", "differentiation",
     "Differentiation in Normed Spaces",
     "Linear approximation in infinite dimension",
     ["Fr\\'echet and G\\^ateaux derivatives",
      "the chain rule, and backpropagation as its reverse-mode evaluation",
      "the mean value inequality; higher derivatives"],
     "3.1", "---", "---", "MA305 1"),
    (15, None, "optimisation", "Optimisation in Function Spaces",
     "Minimizers, from existence to equations",
     ["necessary conditions for extrema; convexity",
      "existence of minimizers by weak compactness and lower "
      "semicontinuity",
      "the Euler--Lagrange equation; an excursion in classical mechanics",
      "gradient descent in Hilbert space"],
     "3.2--3.4", "5.6 (Mazur)", "---",
     "MA305 2; Sch\\\"olkopf \\& Smola 6"),
    (16, None, "optimal-control", "Optimal Control",
     "Steering a system at least cost",
     ["linear control systems and controllability",
      "optimal control problems; the Pontryagin maximum principle",
      "links with dynamic programming and reinforcement learning"],
     "---", "---", "---", "MA305 3--5"),
    # ----------------------------------------------------------- Part V
    (17, "Towards Distributions", "distributions",
     "A First Look at Distributions",
     "Derivatives for functions that have none",
     ["test functions and distributions",
      "derivatives in the sense of distributions; weak solutions",
      "multiplication by smooth functions",
      "tempered distributions and the Fourier transform"],
     "6.1--6.5", "---", "22--25", "---"),
    # --------------------------------------------------------- appendix
    (0, None, "background", "Results Used from Topology and Measure Theory",
     "What this book takes from the other books of the series",
     ["metric and topological spaces, completeness, Baire's theorem",
      "compactness, Tychonoff's theorem, Arzel\\`a--Ascoli, "
      "Stone--Weierstrass",
      "Zorn's lemma",
      "the Lebesgue integral and the spaces $L^p$"],
     "Appendix (The Lebesgue integral)", "Appendices A--B",
     "Appendices I--III", "---"),
]

TEMPLATE = r"""% {kind} {num}: {title} -- not written yet
\chapter{{{title}}}
\label{{ch:{slug}}}
\chaptersubtitle{{{subtitle}}}

\begin{{chapterplan}}
\begin{{itemize}}
{items}
\end{{itemize}}
\end{{chapterplan}}

\begin{{sources}}
\begin{{tabular}}{{@{{}}lp{{0.68\linewidth}}@{{}}}}
Sasane & {sas} \\
Bowers \& Kalton & {bk} \\
Jacob \& Evans & {je} \\
Other sources & {other}
\end{{tabular}}
\end{{sources}}
"""

SOLUTIONS = """% Solutions to the exercises of {kind} {num}: {title}
% (none yet: the chapter is not written)
"""


def file_stem(num: int, slug: str) -> str:
    return f"A-{slug}" if num == 0 else f"{num:02d}-{slug}"


def main() -> None:
    book = Path(__file__).resolve().parent.parent / "book"
    for (num, _part, slug, title, subtitle, items,
         sas, bk, je, other) in CHAPTERS:
        stem = file_stem(num, slug)
        kind, label = ("Appendix", "A") if num == 0 else ("Chapter", num)
        path = book / "chapters" / f"{stem}.tex"
        if not path.exists():
            body = "\n".join(
                textwrap.fill(f"\\item {it}", width=78, initial_indent="  ",
                              subsequent_indent="        ",
                              break_on_hyphens=False,
                              break_long_words=False)
                for it in items)
            path.write_text(TEMPLATE.format(
                kind=kind, num=label, slug=slug, title=title,
                subtitle=subtitle, items=body, sas=sas, bk=bk, je=je,
                other=other))
            print("wrote", path.relative_to(book))
        sol = book / "solutions" / f"{stem}.tex"
        if not sol.exists():
            sol.write_text(SOLUTIONS.format(kind=kind, num=label,
                                            title=title))
            print("wrote", sol.relative_to(book))

    # chapters.tex and the inputs of solutions.tex
    lines, sols = ["% Table of contents of the book: one \\include per "
                   "chapter", ""], []
    appendix = False
    for (num, part, slug, *_rest) in CHAPTERS:
        stem = file_stem(num, slug)
        if part:
            lines += [f"\\part{{{part}}}"]
        if num == 0 and not appendix:
            lines += ["", "\\appendix"]
            appendix = True
        lines.append(f"\\include{{chapters/{stem}}}")
        sols.append(f"\\input{{solutions/{stem}}}")
    (book / "chapters.tex").write_text("\n".join(lines) + "\n")
    (book / "solutions-list.tex").write_text("\n".join(sols) + "\n")
    print("wrote chapters.tex and solutions-list.tex")


if __name__ == "__main__":
    main()
