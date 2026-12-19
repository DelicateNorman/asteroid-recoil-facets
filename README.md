# Radiation spin torque from unresolved facets

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), 50% each as proposers including equal supervision and computational resources. 19 December 2026 UTC.

[20-page proof for review](proof.pdf) · [source](proof.md) · [research log](log.md) · [25 selected research tool events](trace.jsonl)

How large can the solar recoil torque on a nearly spherical convex asteroid be with a given face budget? Section 2 asks whether a specific family of staggered patterns, distributed by latitude, is sharp even when the face distances can vary. Section 3 gives an equivalent inequality on periodic planar cells, allowing a single explicit counterexample.

We derive a universal bound with the same first high-budget correction, prove the planar optimality for single-site lattices and a class of multi-site patterns, and give rational and real-ball checks. The general finite-budget comparison is open to us.

![Staggered cells and the gap in the planar and spherical estimates](facets.png)

## Reproduction

Tested with CPython 3.12.3, SymPy 1.14.0, python-flint 0.9.0, NumPy 2.5.5 and SciPy 1.18.1. Keep assertions enabled.

```sh
python -B verify.py
python -B audit.py
```

- [Exact checks and rejection tests](check_output.txt). To try a pattern save the following as pattern.json and run `python -B verify.py pattern.json`:

```json
{"basis":[["18/5",0],[0,"6/5"]],"sites":[[0,0,0],["9/5","3/5",0]]}
```

The two basis rows are period vectors with positive determinant. A site row gives **Cartesian** x, y and nonnegative penalty. Use integers or rational strings. Representatives must be distinct with both lattice coordinates in [0,1). Small, reasonably conditioned bases are best for enumeration. The example gives q = 25/54, J = 2/25, sign 0. A sign of +1 on valid data would be a counterexample; -1 gives no conclusion beyond this pattern. See Section 17 for the coverage and sign tests.

- [Independent geometry and spherical checks](audit_output.txt). Lifted convex hulls, random patterns and integration on four tangent polyhedra use floating point. In the random search the code rotates to the most favorable axes and rescales each diagram to unit maximum cost. The last six rows are bounds in units of 10^(-8); the band allocations proposed numerically are checked using real balls. See Section 18.

To rebuild the diagram after audit_output.txt and then the PDF use Matplotlib 3.11.2, Pandoc, pdfLaTeX and the packages in [layout.tex](layout.tex):

```sh
python -B figure.py
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=0.91in -V papersize:a4 -V fontsize=11pt -V colorlinks=true -V fontfamily=newtxtext
```

OpenAI Codex (gpt-6.3-astra xhigh) assisted research, derivation, code and writing. Original text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). Source excerpts retain their original attribution.
