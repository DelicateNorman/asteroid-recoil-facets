# Research record · 19 December 2026 UTC

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers. OpenAI Codex (gpt-6.3-astra xhigh) assisted the search, derivations, code, checks and writing. [25 selected research tool events](trace.jsonl), redacted, UTC. Some excerpts are truncated or merge PDF columns. Full references in [Section 20](proof.md).

## Scope and sources

- Read [Golubov et al.](https://arxiv.org/abs/1603.01548v2), Sections 2.2–2.3. Checked the sign of the recoil and the azimuthal average of the incidence cosine against (23)–(26). The normal latitude and the radial colatitude must be distinguished. This is zero obliquity, not a uniform average over all solar directions.
- Compared [Statler](https://arxiv.org/abs/0903.1119v1) on numerical sensitivity to unresolved topography, [Breiter and Michalska](https://arxiv.org/abs/0805.2526v3) on harmonic expansion and [Pyrohova and Golubov](https://doi.org/10.18372/2411-6602.11.2135) on perturbations of ellipsoidal shapes. Checked the model context in [1901.02555](https://arxiv.org/abs/1901.02555v1) and [2104.11840](https://arxiv.org/abs/2104.11840v1). The face limit here allows angular frequencies to grow as the radial band shrinks.
- Searched arXiv, Crossref and OpenAlex for maximal, convex, analytic and shape-dependent YORP, sensitivity, topography, resolution, covering and directional moments. Screened 200 distinct citation records from the five indexed preprints by title keywords. One Crossref search returned HTTP 429. No prior statement or resolution found; this screen cannot exclude one.
- Screened overlapping Commons tables of sizes 5543, 411 and 85, contribution records, and 3277 GitHub issues through #3478 with updates through #3503. Other hits included vacuum torque and a spherical covering question in a different setting.

## Checks

- Recomputed the column cell by integrating transverse slices. Verified the concavity, unit-circle product and signed triangle identities symbolically, including the role of negative subtriangles. The local upper estimate can fail for a severely obtuse triangle. This rules out extending that argument unchanged.
- The chart comparison uses exact affine cost differences in the direction from polyhedra to the plane; an approximate comparison alone would require control of nearly coinciding sites. The reverse direction fixes a finite pattern before taking the thin-shell limit. Checked area and site loss from seams, strict budget slack, and the fixed adjustment region needed for the converse.
- Compared exact polygon clipping with numerical lifted hulls. Tested signs on both sides of equality by 10^(-20) and rejected a coverage defect from a penalty of 10^(-20). Tested the surface normalization at four resolutions independently of the planar search. The ball bounds are for the ordered limits; the search and surface quadrature are diagnostic only. [Instructions](README.md).

Original text and data CC BY 4.0; original code Apache-2.0.
