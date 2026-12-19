# How much spin torque can unresolved asteroid facets produce?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal proposers. Research note for review, 19 December 2026 UTC.

## 1. The physical observable

Consider the axial component of normal YORP, the radiation recoil torque changing an asteroid's spin. Use a circular orbit, zero obliquity, uniform solar azimuth in the equatorial plane, a convex body and instantaneous Lambertian re-emission. Ignore lateral heat flow and tangential recoil. These assumptions isolate a shape effect. For unit spin axis $k$ and outward normal $n$, the mean positive incidence cosine is $|k\times n|/\pi$ by integrating a positive half cosine. The emitted momentum normal to the surface is $2/3$ of the energy divided by light speed by Lambert's law. Thus the dimensionless shape observable is
$$
         T(K)=\int_{\partial K} k\cdot(r\times n)\, |k\times n|\,dS .
$$
Here $r$ is measured from the center of mass in units of the inner radius $R$, with area in units of $R^2$. The signed physical recoil torque along $k$ is
$$
                    -\frac{2\Phi R^3}{3\pi c}T(K)
$$
for solar energy flux $\Phi$ and light speed $c$. See Golubov et al. [1], (22)–(26). Direct incident momentum contributes zero to the mean axial torque: opposite directions have the same projected silhouette, with the moment arm perpendicular to the rays unchanged along each chord. We maximize magnitude; reflecting in a plane through the spin axis changes the sign.

The question concerns a worst case compatible with a thin radial shell and a bound on actual planar faces. It is neither a statistical model of the topography nor an estimate obtained by triangulating a fixed smooth object. In particular the angular scale of the surface features may shrink as the shell narrows. This distinguishes the calculation from a perturbation restricted to finitely many fixed shape harmonics.

\newpage

## 2. Proposed sharp law

Let $B$ be the closed unit ball centered at zero, $k=(0,0,1)$, $0<a<1$, and $\mu=\sqrt{1-a^2}$. Consider uniform convex polyhedra
$$
             B\subseteq K\subseteq\mu^{-1}B
$$
invariant under a half turn about $k$ and reflection in the equatorial plane. These symmetries fix the center of mass and make $k$ a principal axis. They allow nonzero axial torque. No dynamical stability condition is imposed. For fixed $Q>8\pi/(3\sqrt3)$ allow at most $\lfloor Q/a^2\rfloor$ faces, counting maximal planar faces. Put
$$
                    M_a(Q)=\sup_K |T(K)|/a^2
$$
and use zero for an empty class. The radial uncertainty is approximately $a^2/2$; $a$ bounds the sine of the angular separation of a radial direction from its face normal.

Use surface measure $d\omega$ on the unit sphere and colatitude $\theta$. Define
$$
   w=\sin\theta\,|\cos\theta|,\quad q_0=\frac2{3\sqrt3},\qquad
   \mathcal L(Q)=\sup_{\substack{q\ge q_0\\ \int q\,d\omega\le Q}}
                    \int w F(q)\,d\omega .
$$
The supremum is over measurable densities. For $q\ge q_0$ use the unique $D\in[3/2,2)$ solving
$$
       q=\frac1{2D\sqrt{2D-D^2}},\qquad
       F(q)=\frac{(D-1)(2D-3)}6 .
$$

**New question.** For every such fixed $Q$, is
$$
                \limsup_{a\downarrow0} M_a(Q)=\mathcal L(Q)?
$$
The right side is achievable in the limit with all faces tangent to the inner sphere. Does it remain optimal when the normals can be irregular and face distances from the center can vary? A strict improvement at one fixed $Q$ suffices to disprove the formula.

\newpage

## 3. A planar test equivalent to the question

Use a rank-two translation lattice and $m$ distinct sites modulo the lattice in a period of area $A$, with nonnegative periodic penalties $\lambda_i$. Include all translates of the sites $c_i$. At every planar point $X$ require
$$
             \min_i (|X-c_i|^2+\lambda_i)\le1.
$$
Use a minimizing index $i$; ties are null sets. Write $p=X-c_i$ and
$$
            q=m/A,\qquad J=\frac1{2A}\int_{\rm period}
                                      (p_x^2-p_y^2)\,dX .
$$
Inactive sites can be removed. The pieces are polygons because cost differences are affine. This is a periodic power diagram with a covering constraint.

**Results in this note.**

1. Every pattern has $q\ge q_0$. Staggered columns attain $J=F(q)$ at each density. The formula in Section 2 for all $Q$ is equivalent to the single planar assertion
$$
                       J\le F(q)\qquad\text{for all patterns.}
$$
2. The planar assertion holds with equal penalties if an ordinary Delaunay triangulation has no excessively obtuse triangles. In particular it holds for all single-site lattices. We give the precise test in Section 10.
3. With arbitrary penalties, $J\le 1/6-1/(64q^2)$. This bound and the construction match through the first correction at high density. In spherical variables, with $S=\int w^{1/3}\,d\omega$,
$$
  \mathcal L(Q)\le\liminf_{a\downarrow0} M_a(Q)
   \le\limsup_{a\downarrow0} M_a(Q)
   \le\frac{2\pi}{9}-\frac{S^3}{64Q^2}.
$$
The outer terms differ by $o(Q^{-2})$ as $Q\to\infty$. The limits are ordered: the shell narrows at fixed $Q$ first.

Both the angular allocation of faces and the best pattern at a fixed local density matter. The equivalence lets a single periodic counterexample settle the physical comparison.

\newpage

## 4. Why the staggered columns give this curve

Since penalties are nonnegative, ordinary unit disks centered at the sites cover. In a periodic ordinary Delaunay triangulation every circumradius is at most one, by the empty disk property. One may pass to a large multiple of the period and triangulate cocircular polygons periodically. For clarity, lift $c$ to $(c,|c|^2)$ and project the lower faces: supporting planes are precisely empty-circle tests by completing the square. The lower surface covers the plane, as the projected sites span the plane by convex combinations and the quadratic height is coercive. Equivalently one can first truncate to a large disk; faces above any fixed inner region stabilize since surrounding sites bound the slopes and heights of supporting planes there. Euler's formula on the torus and edge counting give $2m$ triangles per period. For angles $A_i$ and circumradius $r$ the area is $2r^2\prod\sin A_i\le3\sqrt3/4$ by concavity of log sine. Thus $q\ge q_0$.

Now let $b=\sqrt{2D-D^2}$ and use the lattice generated by $(0,2b),(D,b)$, with zero penalties. Relative to a site, its nearest-site cell is
$$
               |y|\le b,\qquad |x|\le1-(b/D)|y|.
$$
Indeed comparisons to $(0,\pm2b)$ and $(\pm D,\pm b)$ give these bounds and the resulting area $2Db$ already equals the covolume. Every vertex has norm one. The moment is
$$
 J=\frac{2}{2Db}\int_0^b
          \left[\frac{(1-yb/D)^3}{3}-y^2(1-yb/D)\right]dy
   =\frac{(D-1)(2D-3)}6 .
$$
As $D$ rises from $3/2$ to $2$, $q$ increases continuously from $q_0$ to infinity. Direct substitution gives
$$
             q^2(1/6-F(q))=\frac{2D-1}{24D^3}
                      \ \longrightarrow\ \frac1{64}.
$$
So a unit covering constraint still permits highly elongated cells and a finite directional bias as $q$ increases.

\newpage

## 5. Allocation of the density

For $D>3/2$ one finds
$$
 \begin{aligned}
 F'(q)&=\frac{D^{5/2}(2-D)^{3/2}(4D-5)}{3(2D-3)},\\
 F''(q)&=-\frac{2D^4(2-D)^2}{3(2D-3)^3}
       \left(32z^3+14z^2+3/2\right),\qquad z=D-3/2 .
 \end{aligned}
$$
The marginal gain decreases continuously from infinity to zero. For any $\eta>0$ let $q_\eta(u)$ maximize $w(u)F(q)-\eta q$. It equals $q_0$ for $w=0$ and otherwise solves $wF'(q)=\eta$. It is continuous and bounded. The integral of $q_\eta$ decreases continuously and strictly from infinity to $4\pi q_0$ as $\eta$ increases. Taking it equal to $Q$ attains $\mathcal L(Q)$ by the pointwise supporting inequality. In particular $\mathcal L$ is continuous at each admissible budget.

Let $C=2\pi/9=\int w/6\,d\omega$ and
$$
      S=\int w^{1/3}\,d\omega
       =2\pi\,\mathrm B(7/6,2/3).
$$
The beta integral follows by setting $t=\sin^2\theta$ on a hemisphere. The last expression in Section 4 for the scaled deficit is decreasing in $D$. Thus Hölder's inequality gives
$$
   C-\mathcal L(Q)\ge \frac{1}{64}\inf_q \int w/q^2\,d\omega
                         \ge \frac{S^3}{64Q^2}.
$$
For the reverse leading estimate use
$$
             q=q_0+(Q-4\pi q_0)w^{1/3}/S .
$$
The integrand $Q^2w(1/6-F(q))$ converges almost everywhere to $S^2w^{1/3}/64$ and is dominated for large $Q$ by a constant times $w^{1/3}$. This proves the high-density expansion of the reference value.

\newpage

## 6. A loss identity for arbitrary penalties

On the periodic plane set
$$
         f(X)=\tfrac12\big(1-\min_i(|X-c_i|^2+\lambda_i)\big)\ge0.
$$
In each open cell $\nabla f=-p$. Across a common edge of cells $i,j$ the gradient jumps by $c_j-c_i$, perpendicular to the edge and pointing toward cell $j$. Write $d_e=|c_j-c_i|$, $\nu_e=(c_j-c_i)/d_e$, and $L_e$ for edge length. The distributional second derivative is
$$
      \partial_{xx} f=-1+H,\qquad
      H=\sum_e h_e\,ds_e,\qquad h_e=d_e(\nu_e\cdot e_x)^2 ,
$$
where $ds_e$ is length measure. Work with whole edges counted once per period, passing to a larger period if needed. The mass of $H$ is $A$. Integration by parts gives
$$
                \int p_x^2\,dX=\int f\,dX-\int f\,dH .
$$
These relations also follow by summing ordinary integrations by parts on the cells; continuity of $f$ identifies the two traces. There is no contribution from isolated vertices.

Substitute $2f=1-p_x^2-p_y^2-\lambda_i$ to obtain the exact decomposition
$$
       \frac16-J=
         \frac{2}{3A}\int p_y^2\,dX+
         \frac{1}{6A}\int\lambda_i\,dX+
         \frac{1}{3A}\int f\,dH .
$$
Here the penalty is that of the active site at each point. All three terms are nonnegative, but simply setting the penalties to zero changes the assignment of the first and third terms. It need not preserve their values.

For a cell of area $U$ every horizontal slice has length at most two by the disk constraint. The integral of $p_y^2$ is therefore at least $U^3/48$: the minimizing slice profile fills width two at the smallest absolute heights first, up to $|p_y|=U/4$. Summing by convexity yields a contribution at least $1/(72q^2)$ from the first term.

\newpage

## 7. Edge cost and the first correction

Along an edge of length $L$, the second tangential derivative of $f$ is $-1$. Since both endpoint values are nonnegative, at distance $s$ from one endpoint
$$
               f\ge s(L-s)/2,\qquad \int_e f\,ds\ge L^3/12 .
$$
To use this bound we need the directional estimate
$$
                        \sum_e h_e\le4m .
$$

Remove cells with empty interior and keep vertices at genuine junctions. This does not change the minimum cost function. All remaining cells are bounded convex polygons, and on a sufficiently large quotient they form a cell decomposition of the torus. If $V,E,m'$ count vertices, edges and active cells per period, $V-E+m'=0$ and $3V\le2E$ give $V\le2m'\le2m$.

At a junction $P$, all incident sites lie in the unit disk about $P$. In circular cell order these sites trace a convex polygon. Indeed at a tie, the winner in a small displacement $v$ maximizes $v\cdot c_i$ among tied sites, since the common quadratic term cancels. Exactly the exposed vertices occupy sectors of positive angle, ordered by their exterior normal cones. Hence
$$
    \sum_{e\ni P} h_e\le
      \sum_{\text{successive sites }i,j}|(c_i-c_j)_x|\le4 .
$$
The final sum is twice the horizontal width of this polygon. Counting each edge twice proves the estimate even at multiple ties.

Since $\sum h_e L_e=A$, weighted convexity now gives
$$
 \frac1{3A}\int f\,dH
 \ge\frac1{36A}\sum_e h_e L_e^3
 \ge\frac{A^2}{36(4m)^2}=\frac1{576q^2}.
$$
Combining with Section 6 gives
$$
                       J\le U(q):=\frac16-\frac1{64q^2}.
$$
This is the high-density correction with its full coefficient. Neither edge counting alone nor the transverse moment alone gives it. The remaining finite-density gap is positive at all finite $q$ by Section 4.

\newpage

## 8. A signed triangle formula for equal penalties

Equal penalties give an ordinary nearest-site assignment. Use the periodic Delaunay triangulation of Section 4. Identify the plane with the complex numbers, real axis in the $x$ direction. Write $Z$ for a planar variable in this notation. For a counterclockwise Delaunay triangle with circumcenter $O$ and radius $r$, write its vertices $O+r x,O+r y,O+r z$, so $|x|=|y|=|z|=1$. Its area is denoted by $\Delta$. Define
$$
                       P=x^2+y^2+z^2+xy+yz+zx .
$$
We claim the contribution of this triangle to the integral of $(p_x+i p_y)^2$ in a **signed** decomposition is
$$
                            \Delta r^2 P/6.
$$
In particular $J$ is the area average of $r^2\operatorname{Re} P/12$. This need not describe the integral over the triangle as a spatial subset.

To see the decomposition, fan each Voronoi cell from its site to its consecutive vertices (circumcenters). A Voronoi edge lies on the perpendicular bisector of a Delaunay side. Split it at the side midpoint, using signed segments if the midpoint lies outside the edge. The two signed fan triangles add to the original integral of the polynomial with origin at that site, by additivity along the common line. For a zero-length dual edge the contributions cancel as well. Regroup by circumcenter: for each oriented Delaunay side with endpoints $A,B$ and midpoint $M$, take the triangles
$$
                       (A,M,O),\quad (B,O,M)
$$
with their respective first vertices as origins. The signs here can also be read along a bisector: for the cell at $A$ the edge runs from the right circumcenter of $AB$ to its left circumcenter, through $M$ in the signed sum.

This splitting matters for obtuse triangles. Replacing signed areas by absolute areas would overcount, even though the actual nearest-site cells contain their sites.

\newpage

## 9. Moment and area identities

On a triangle with vertices $0,u,v$ the average of $Z^2$ is $(u^2+uv+v^2)/6$ by barycentric integration. For the side from $x$ to $y$ in unit coordinates the two signed areas in Section 8 are each $r^2\operatorname{Im}(\bar x y)/4$. Relative to the first endpoint the other two vertex vectors are $r(y-x)/2,-rx$; relative to the second they are $-ry,r(x-y)/2$. The combined integral is
$$
             \frac{r^4}{12}\operatorname{Im}(\bar x y)(x^2-xy+y^2).
$$
Sum cyclically. Using $\bar x=1/x$ etc. and multiplying through by $xyz$ gives
$$
  \sum_{\rm cyc}(y/x-x/y)(x^2-xy+y^2)
                     =P\sum_{\rm cyc}(y/x-x/y).
$$
Since $\Delta=(r^2/2)\sum_{\rm cyc}\operatorname{Im}(\bar x y)$, the claim follows.

Put $s=x+y+z$, $t=xyz$, $H=|s|^2$, $A_*=\Delta/r^2$. We have $xy+yz+zx=t\bar s$ and
$$
 \begin{aligned}
  16 A_*^2&=27-18H-H^2+8\operatorname{Re}(s^3/t),\\
  |P|^2&=H^2+H-2\operatorname{Re}(s^3/t)\\
       &=(3H^2-14H+27-16A_*^2)/4 .
 \end{aligned}
$$
For the first identity, the product of the three unit-circle side lengths is $4 A_*$ by the circumradius formula. Its square equals
$$
                   -[(x-y)(y-z)(z-x)/t]^2 ,
$$
using the conjugates. Expand the product or use the discriminant of $Z^3-sZ^2+t\bar s Z-t$. The second identity follows from $P=s^2-t\bar s$. Section 10 will use both, including the sign of the mixed term.

\newpage

## 10. An exact range of planar optimality

Suppose penalties are equal and a periodic Delaunay triangulation has
$$
                 H=|x+y+z|^2\le 11/3
$$
on each triangle. Choose $D$ from Section 2 with $q=1/(2A_*)$. The triangle with vertices $-1,D-1\pm i\sqrt{2D-D^2}$ has the same normalized area $A_*=D\sqrt{2D-D^2}$, with $H_0=(2D-3)^2\le1$ and $t=-1$. It realizes
$$
            16 A_*^2=27-18H_0-H_0^2-8H_0^{3/2}.
$$
By Section 9, $16 A_*^2\ge27-18H-H^2-8H^{3/2}$. The right side is decreasing, hence $H\ge H_0$. The excess in squared moment over the comparison triangle is
$$
              (H-H_0)\,[3(H+H_0)-14]/4\le0 .
$$
Thus $|P|\le (2D-3)^2+(2D-3)=12F(1/(2A_*))$. Since $r\le1$,
$$
       r^2\operatorname{Re} P/12\le F(1/(2\Delta)).
$$
The area average of $1/(2\Delta)$ is $m/A$ by the triangle count. Concavity of $F$ proves $J\le F(q)$.

This covers every nonobtuse triangulation: $H=9-\sum_{\rm sides}|x-y|^2=1-8\prod_j\cos A_j$ by the sine law and the triangle cosine identity. For a single-site lattice, rotate an empty circumdisk through $\pi$ around the midpoint of any triangle side. The opposite vertex is sent to another site. An obtuse angle opposite this side would put the new site strictly inside the disk, which is impossible.

The local inequality is not universal: three unit-circle points coalescing near $+1$ have $\operatorname{Re} P/12\to1/2$. With radius one these signed contributions exceed $1/6$. Their neighboring triangles matter; this is not a covering counterexample.

\newpage

## 11. From surface torque to the sphere of directions

Write $K=\{r:b_i\cdot r\le1\}$ with one vector per face. Then $|b_i|\le1$ and
$$
              g(u)=\max_i b_i\cdot u,\qquad \mu\le g\le1
$$
on the sphere. The radial point is $r=u/g$. Away from boundaries let $p=\nabla_S g=b_i-gu$ on the winning face, so $|p|\le a$. Use the standard colatitude and azimuth basis $e_\theta,e_\phi$. The radial area formula gives
$$
       n\,dS=\frac{gu+p}{g^3}\,d\omega,\qquad
       k\cdot(r\times n)\,dS=g^{-4}\sin\theta\,p_\phi\,d\omega .
$$
Here $p_\phi=p\cdot e_\phi$; similarly for $p_\theta$. In $T$ we may subtract $\sin\theta$ from $|k\times n|$ because $\sin\theta\,p_\phi=\partial_\phi g$ and the resulting subtracted integrand integrates to zero by periodicity of $g^{-3}$ along parallels.

Since $n=u+p+O(a^2)$ uniformly, the horizontal norm satisfies
$$
             |k\times n|=\sin\theta+\cos\theta\,p_\theta
                                       +O(a^2/\sin\theta).
$$
For $\sin\theta>4a$ use the Hessian bound for the Euclidean norm away from zero; for smaller positive sine use the Lipschitz estimate. The prefactor cancels the possible pole singularity. Consequently, uniformly in the number of faces and their aspect ratios,
$$
        T(K)=\int \sin\theta\cos\theta\, p_\theta p_\phi\,d\omega+O(a^3).
$$
Let $e_x=(e_\theta+\operatorname{sgn}(\cos\theta)e_\phi)/\sqrt2$ and take the opposite combination for $e_y$. The leading integrand is $w(p_x^2-p_y^2)/2$. The weighted quadratic form extends continuously by zero through poles and equator.

\newpage

## 12. Local coordinates without a separation assumption

Take a center $u_0$, identify its tangent plane with $\mathbb R^2$ in any orthonormal frame, and let $X$ range over a square of side $L>20$ centered at zero. First hold $L$ fixed as $a\downarrow0$. Use the chart
$$
        u(X)=\frac{u_0+aX}{\sqrt{1+a^2|X|^2}},\qquad
        d\omega=\frac{a^2\,dX}{(1+a^2|X|^2)^{3/2}} .
$$
For $b_i=\beta_i u_0+a c_i$ the face competition is **exactly** minimization of
$$
        |X-c_i|^2+\lambda_i,\qquad
        \lambda_i=2(1-\beta_i)/a^2-|c_i|^2\ge0.
$$
Nonnegativity follows from $a^2|c_i|^2\le1-\beta_i^2$. The minimum equals $|X|^2+2(1-g(u(X))\sqrt{1+a^2|X|^2})/a^2$, hence is at most $1+O_L(a^2)$. In a winning cell
$$
             p/a=c_i-X+O_L(a)
$$
in ambient coordinates, by $p=b_i-gu$ and $g=1+O(a^2)$. Distinct sites with the same planar center can be reduced to the smallest penalty. No estimate uses a minimum site separation.

For the reverse construction, for bounded centers and penalties choose
$$
           b_i=\sqrt{1-a^2(|c_i|^2+\lambda_i)}\,u_0+a c_i .
$$
Then $|b_i|\le1$, exactly one for zero penalty. The effective planar penalties converge to the specified ones, with $O_L(a^2)$ error for bounded data on the square. A fixed finite pattern therefore has the desired winners almost everywhere in the limit, by strict inequalities outside finitely many bisectors. If its minimum cost is uniformly below one it enforces $g\ge\mu$ throughout the square for small $a$. This direction uses a fixed pattern and strict covering slack, not uniform stability of arbitrary diagrams.

\newpage

## 13. An upper transfer by square averaging

Let $G$ be either the proved planar bound $U$ or, conditionally, $F$. Let
$$
          \psi_G(w,\eta)=\sup_{q\ge q_0}(wG(q)-\eta q),\qquad\eta>0 .
$$
Both bounds are increasing, continuous and concave. In the square of Section 12 keep sites whose winning regions meet it, say $N$ of them. They lie within distance two of the square. Repeat these data with period $L$ along the two coordinate axes. This still covers to cost $1+O_L(a^2)$, and copies do not affect winners farther than five from the boundary. Remove coincident copies as necessary. Rescale all lengths by $(1+C_L a^2)^{-1/2}$ and penalties by its square, choosing $C_L$ to ensure unit coverage. The density is at most $(1+C_L a^2)N/L^2$.

Use the planar bound with the objective axes at $u_0$, irrespective of the square orientation. The normalized moment before rescaling is multiplied by $1+C_La^2$ relative to the rescaled one. The difference between the original and periodized objectives is $O(1/L)$ because all winning distances are bounded. By Section 11 and continuity of the weighted form, the uniform square average of the leading spherical integrand divided by $a^2$ is at most
$$
       \psi_G(w(u_0),\eta)+
          \eta(1+O_L(a^2))N/L^2+O(1/L)+o_L(1).
$$
Here $o_L(1)$ tends to zero at fixed $L$, uniformly in center, frame and body. The coefficient of $N$ absorbs both rescalings.

Choose a uniform rotation of the frame and center together. For each fixed $X$ the image $u(X)$ is uniform, so this averaging recovers the spherical integral after multiplication by $4\pi$. A face can meet the square only when its unit normal lies in the chart square enlarged on each side by three in planar units: the angular separation is at most $\arcsin a$ and the inverse chart has differential norm $(1+O_L(a^2))/a$ there. Hence
$$
         4\pi\,\mathbb E N\le (Q/a^2)a^2(L+6)^2 .
$$
This bound does not assume a uniform distribution of normals.

\newpage

## 14. Consequences and the construction in the opposite direction

Reflect the body in a meridian if necessary so that $T\ge0$. This preserves both imposed symmetries. First send $a$ to zero, then $L$ to infinity in Section 13, to obtain
$$
         \limsup_{a\downarrow0} M_a(Q)
          \le \int\psi_G(w,\eta)\,d\omega+\eta Q .
$$
For $F$ take the multiplier in Section 5. For $U$ the maximizing density is $\max(q_0,(w/(32\eta))^{1/3})$. Choose the multiplier giving total $Q$, possible by continuity and the endpoint limits. This gives the supremum of $\int wU(q)$ under the same budget, at most $C-S^3/(64Q^2)$ by Hölder. This last bound is unconditional.

**Construction principle.** In finitely many regular regions on a fundamental quarter of the sphere, specify periodic planar patterns of Section 3. Take the other quarters by the imposed symmetries. Write $q(u),J(u)$ for the piecewise constant densities and moments. If $\int q<Q$ then
$$
                    \liminf_{a\downarrow0}M_a(Q)\ge
                                  \int w J\,d\omega .
$$
Here regular regions can be taken to be finite unions of patches bounded by piecewise smooth curves, off the pole and equator. One can omit small caps and bands with negligible cost as described below. The integrand in Section 11 is preserved under the two symmetries: the half turn preserves both components in the moving basis, and equatorial reflection reverses both the meridional component and $\cos\theta$.

To provide covering slack first multiply planar lengths by $1-\delta$, penalties by $(1-\delta)^2$. This multiplies density by $(1-\delta)^{-2}$ and moment by $(1-\delta)^2$. Fix $\delta$ small enough for strict budget slack. At the end let $\delta$ decrease to zero. We give packing details because there is no single constant orientation or density on the spherical surface.

\newpage

## 15. Packing finite patterns into the shell

Tile all but a small fraction of each regular region by disjoint chart squares as in Section 12. More explicitly, fix a small $\xi>0$ and first subdivide into finitely many patches with Cartesian charts having length distortion at most $1+\xi$ in either direction (normal coordinates on small disks suffice). Place a coordinate grid of step $(1+3\xi)aL$ in each chart and keep full grid boxes inside the patch. At each box center take the orthonormal frame nearest its coordinate frame by polar decomposition. A square of Section 12 fits inside the box for small $a$ by Taylor expansion: the derivative from the orthonormal frame to coordinates differs from the identity by at most $\xi$, and the remainder is $O((aL)^2)$ for fixed charts. The lost area fraction is $O(\xi)+o(1)$ since the finite patch boundaries have vanishing tubular area.

On each square orient the specified pattern along the local objective axes at the center. Keep sites within two of the square, and map them by the reverse formula in Section 12. Counts are $q_{\rm scaled}L^2+O(L+1)$, and the average moment before mapping differs from the scaled periodic value by $O(1/L)$: for both estimates only the boundary strip of fundamental tiles is exceptional. Orientations cause no difficulty. At fixed $L$ the number of sites is uniformly bounded and the distinct sites have fixed positive separation. A change of winner by a penalty error $O_L(a^2)$ must be within $O_L(a^2)$ of a bisector, so the convergence is uniform for this finite list of patterns. Other squares cannot change the result except within a strip of bounded width in planar units: their added normals lie within angular distance $3a$ of their own squares, and a winner lies within $\arcsin a$ of its ray.

Fill the uncovered part with unit normals from a maximal $a/2$-separated set there. Its size times $a^2$ is bounded by a constant times the area of the $a$-neighborhood of the uncovered set, by disjoint disks. This area is $O(\xi+1/L)+o(1)$ plus any omitted caps and bands, by summing square perimeters times $a$. Include symmetry copies; this costs at most a constant factor. Unit normals this close enforce $g\ge\mu$. They also only affect boundary strips inside the squares.

\newpage

## 16. Completing the equivalence

Summing the estimates of Section 15 shows that the number of proposed planes times $a^2$ is bounded by the scaled budget integral plus an arbitrarily small error; redundant planes can only lower the face count. The moment is recovered up to an arbitrarily small error because the normalized leading integrand is bounded. For fixed slack first take the omitted area and $\xi$ small, then $L$ large, and finally $a$ sufficiently small. Thus the slack absorbs all excess counts, including rounding. The chart covering inequalities enforce both shell bounds. This proves the construction principle. With zero penalties every plane used is tangent.

Apply the principle to step approximations of the optimizer of Section 5 at a slightly smaller budget. The prescribed densities are continuous before approximation and take values in a compact interval. Use Section 4 at each selected density. Continuity and then increasing the budget to $Q$ give $\liminf M_a(Q)\ge\mathcal L(Q)$. Together with Section 14 this proves the spherical estimates in Section 3 and one implication of equivalence.

Conversely, suppose a periodic pattern has density $q_*$ and $J_*>F(q_*)$. If $q_*=q_0$, compress the pattern slightly; by continuity this preserves strict improvement and gives $q_*>q_0$ after relabeling. Fix any latitude in the open northern hemisphere away from the pole and set
$$
             \eta=w(\theta_*)F'(q_*),\qquad Q=\int q_\eta\,d\omega.
$$
Thus $q_\eta=q_*$ at this latitude. On a sufficiently narrow band about it and its equatorial reflection, the new pattern gains a fixed positive amount per area in $wJ$ over the original optimizer. The density mismatch per area tends uniformly to zero with the band width. On a disjoint region of fixed positive area with density bounded away from $q_0$, adjust the density by a constant to restore the total. The change there is $o(\text{band area})$ in objective by a bounded derivative.

A strict excess over $\mathcal L(Q)$ remains. Reduce density a little more on the adjustment region for strict slack and approximate the remaining baseline by finitely many staggered patterns, with errors smaller than the excess and slack. Section 14 now gives a strict global improvement. This proves the converse without assuming the existence of an optimal periodic pattern.

\newpage

## 17. Testing a proposed counterexample

It suffices to supply a lattice basis, representative sites and penalties for Section 3. There is no need to specify a planetary radius, a globally closed mesh, or a value of $Q$ if the planar test succeeds. Rotate the pattern if desired, rotating its period vectors as well. For a fixed error second-moment matrix with entries $A^{-1}\int p_i p_j\,dX$ the best $J$ over axes is half its eigenvalue spread.

**verify.py** accepts rational data. Representatives must be distinct in one half-open fundamental parallelogram. If $a,b$ are the basis vectors of positive determinant $A$, a relevant copy shifted by $ia+jb$ must lie within one of the parallelogram. In the first lattice coordinate this gives
$$
              |i|\le1+(|b_x|+|b_y|)/A
$$
by the inverse matrix; similarly for $j$. We can discard any copy outside the axis-aligned bounding rectangle expanded by one. Clip the period polygon by all remaining pair comparisons for each site in turn. The minimum cost on each resulting cell is the selected quadratic, convex, so coverage follows by testing every vertex. This is also a necessary check: if these copies fail to cover at a point, no omitted copy can cover there. If they succeed, omitted copies cannot win in positive area.

The program checks total area, integrates the quadratic by signed triangles relative to the selected site, and uses exact comparisons. In the nontrivial range $0\le J<1/6$, set
$$
                      D_J=(5+\sqrt{1+48J})/4.
$$
The sign of $J-F(q)$ is the sign of $1-4q^2 D_J^3(2-D_J)$. The checker also verifies algebraic identities and rejects malformed geometries and coverage violations in the supplied controls.

Rational inputs suffice in principle for strict counterexamples. First shrink lengths and scale penalties quadratically for strict coverage without losing the gap. The minimum over one period depends uniformly continuously on small data changes after identifying period coordinates, since only boundedly many copies are relevant. The integrated moment is continuous by dominated convergence off tie lines. Perturb the data rationally, preserving nonnegative penalties; translate the origin first to avoid boundary representatives.

\newpage

## 18. Numerical checks and interval bounds

**audit.py** uses a separate lifted convex hull construction of planar cells. It integrates by edge-midpoint quadrature on triangles fanned from an interior point. For each trial it rescales to unit maximum cost and chooses the most favorable rotation. Tests included 600 ordinary random, 600 unequal-penalty random and 600 perturbed staggered patterns. The smallest numerical gaps $F(q)-J$ were approximately $0.00685,0.02089,0.00178$ respectively. This is a search over samples, not an exclusion proof. Three staggered examples and a two-site weighted example were compared with exact clipping.

For the physical expression, the same program constructs tangent polyhedra with staggered rings of normals and the two symmetries. It integrates by face areas and centroids, then compares with the subtracted spherical formula of Section 11 by angular quadrature pulled back to face triangles. For 74, 202, 802 and 3202 faces, the absolute discrepancies in $T$ were under $10^{-14}$. This is a numerical normalization check, not a test of optimality.

The following **outward bounds** on $\liminf M_a(Q)$ from below and $\limsup M_a(Q)$ from above use ball arithmetic and the proofs in this note:

| $Q$ | Achievable lower bound | Universal upper bound |
|---:|---:|---:|
| 5 | 0.14576574 | 0.32885950 |
| 6 | 0.38583521 | 0.44169267 |
| 8 | 0.54031861 | 0.55388475 |
| 12 | 0.63172085 | 0.63402195 |
| 20 | 0.67476760 | 0.67505219 |
| 50 | 0.69442972 | 0.69443898 |

The program partitions $z=|\cos\theta|$ into 128 equal intervals. The measure is $4\pi\,dz$ and a primitive of $w$ in this coordinate is $-(1-z^2)^{3/2}/3$. On each interval use $D=2/(1+t^2)$ with a proposed rational $t$ of denominator $10^{12}$. The interval checks verify $0<3t^2<1$, $t>0$, total budget and objective directly, independently of the floating-point search for $t$. The upper column uses Section 3 with beta evaluated by gamma functions.

\newpage

## 19. Geometry and the gap

![](facets.png){width=98%}

Top: the unit coverage circle and two reference cells. Their sites are the dots. Extra sites per unit area allow strong directional imbalance while keeping the whole cell covered. Middle: the gap between the two planar formulas, not a confidence interval. Bottom: $M$ denotes any limit point of $M_a(Q)$ at fixed $Q$. The vertical segments use the bounds of Section 18. The loss is multiplied by $Q^2$ to display the first correction; the limiting horizontal line is $S^3/64$.

\newpage

## 20. Sources and limits of the model

1. O. Golubov, Y. Kravets, Yu. N. Krugly and D. J. Scheeres, [Physical models for the normal YORP and diurnal Yarkovsky effects](https://arxiv.org/abs/1603.01548v2), [journal record](https://doi.org/10.1093/mnras/stw540). See especially Sections 2.2–2.3 on recoil and the averaged axial component. At zero obliquity the pressure factor in (26) reduces to $2\cos\psi/(3\pi)$ with $\psi$ the normal latitude.
2. T. S. Statler, [Extreme Sensitivity of the YORP Effect to Small-Scale Topography](https://arxiv.org/abs/0903.1119v1), [journal record](https://doi.org/10.1016/j.icarus.2009.03.003). Numerical study of errors due to random unresolved features, including nonconvex ones.
3. S. Breiter and H. Michalska, [YORP torque as the function of shape harmonics](https://arxiv.org/abs/0805.2526v3). We refer to the corrected preprint. Its perturbative expansion in shape harmonics motivates care about regularity and angular resolution.
4. U. V. Pyrohova and O. A. Golubov, [The dependence of the YORP effect on an asteroid shape](https://doi.org/10.18372/2411-6602.11.2135), *Astronomical School's Report* **11** (2015), 135–138. Addresses contributions of different harmonics near ellipsoidal shapes.
5. O. Golubov and D. J. Scheeres, [Systematic Structure and Sinks in the YORP Effect](https://arxiv.org/abs/1901.02555v1), [journal record](https://doi.org/10.3847/1538-3881/aafd2c). Context for shape-dependent coefficients and spin evolution.

Section 2 is newly posed here. The reference law concerns the absolute spin torque, not a relative error divided by a possibly vanishing prediction. The shell bounds are deterministic, and the face budget counts geometric faces, not measured light curves or free coefficients. The model omits nonconvex shadowing, torques from lateral heat conduction, and changes of the shape or spin axis during the averaging. No extrapolation to arbitrary granular surfaces is intended.

**Credit.** Xinglang Zhang and Zhiqing Cui, equal proposal, supervision and computational resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted research, derivations, code and writing. Original text and data CC BY 4.0; original code Apache-2.0.
