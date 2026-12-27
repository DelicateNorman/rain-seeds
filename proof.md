# The first large drop in a sparsely seeded cloud

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. New question and partial results for review.

## 1. Can a vanishing density of partners change an extreme?

A simple warm-cloud model lets drops settle at speeds proportional to the square of their radii. Faster drops overtake slower ones, collide and merge. Equal drops cannot collide in this model. A small population of heavier seeds can start the process.

An attractive approximation follows each seed as it sweeps up small drops independently. To predict the very first large drop one has to use the far left tail of this growth time. This is where an apparently minor change in the growth process can matter: merging two growing drops early can skip a particularly unlikely step. Even a vanishing fraction of seeds may change the extreme law by an order-one shift.

We propose an explicit correction to the independent-collector prediction at a mesoscopic mass threshold. It is generated entirely by finite collision histories. **For review, we prove the corrected law at a lower, logarithmic threshold**, including contributions of arbitrarily many seed ancestors. We also show that the multiplier exists and can be substantially larger than one. Passing to the larger threshold is the open question.

The model is a homogeneous finite population with idealized unit collection efficiency. There is no spatial transport, fragmentation, turbulence or change of drag law at large sizes. We ask about a stochastic scaling limit, not the elapsed time in a real cloud.

\newpage

## 2. Particle model and clock

Use dimensionless units. Let $q=4/3$, $N$ a positive integer tending to infinity, $L=\log N$, $\lambda>0$ fixed and
$$
             M=\lfloor\lambda N/L^q\rfloor .
$$
Initially there are $N$ drops of mass one (monomers) and $M$ drops of mass two (seeds). Each unordered pair of distinct drops with current masses $i,j$ merges to a drop of mass $i+j$ at rate $K(i,j)/N$, where
$$
 K(i,j)=(i^{1/3}+j^{1/3})^2 |i^{2/3}-j^{2/3}|,
 \qquad k_i=K(i,1).
$$
Use the continuous-time Markov chain with these rates. The total mass is $N+2M$, not $N$. Let $\tau_b$ be the first time a drop has mass **at least** the integer $b$, set to infinity if never reached.

To define the time scale use independent mean-one exponential variables $E_j$ and a reference collector with unit monomer concentration:
$$
      F_b(t)=\Pr\left\{\sum_{j=2}^{b-1}\frac{E_j}{k_j}\le t\right\},
      \qquad M F_b(t_{N,b}(x))=e^x.                               \tag{1}
$$
For every fixed real $x$ and all sufficiently large $N$ with $b\ge3$ this defines a unique positive time. If the $M$ collectors grew independently in a constant bath, the probability that none had reached $b$ would converge to $\exp(-e^x)$. We keep the exact quantile in (1): leading logarithmic equivalents alone cannot center an extreme law.

\newpage

## 3. The proposed correction

For $w>0$ form polynomials in $v$ starting with $B_2(v)=w$. For $j\ge3$ use $B_j(0)=0$ and
$$
 B_j'=k_{j-1} B_{j-1}
         +\sum_{i+l=j,\ i>l\ge2} K(i,l)B_iB_l .                    \tag{2}
$$
Define
$$
 W_j=\prod_{i=2}^{j-1}k_i,\qquad
 D_j(w)=\frac{\int_0^\infty e^{-v}B_j(v)\,dv}{wW_j},
 \qquad D(w)=\lim_{j\to\infty}D_j(w).
$$
Empty products are one. These are gain terms only. They do not describe the bulk density of the evolving system. The positive finite limit is proved below.

**Question.** For $b=\lceil\sqrt N\rceil$, is it true that for every fixed $\lambda>0$ and every real $x$,
$$
 \lim_{N\to\infty}\Pr\{\tau_b>t_{N,b}(x)\}
       =\exp\{-D(\lambda a_\infty)e^x\},
 \qquad a_\infty=(\sqrt8/\pi)^{4/3}?                              \tag{3}
$$
Prove this or give a rigorous disproof. The particle law includes collisions of two seed descendants, finite monomer supply, and threshold overshoots. The only independent part of the definition is the reference distribution in (1).

The factor would shift the logarithmic onset variable by $-\log D$ compared with independent collectors. A positive fraction of total water need not be in large drops when $\tau_b$ occurs. We do not ask for a time of complete aggregation or of a prescribed precipitated fraction.

\newpage

## 4. Partial theorem and structure of the argument

Put
$$
 J_c(a)=\int_0^c\left[\log(1+a/y^q)-\frac{a}{a+y^q}\right]dy,
 \qquad J_c(a_c)=1,\qquad 0<c\le\infty .
$$
The positive solution is unique by monotonicity, continuity and the endpoint limits. For $c=\infty$, substitution $y=a^{1/q}z$ and integration by parts in the logarithm give
$$
 J_\infty(a)=(q-1)a^{1/q}\int_0^\infty\frac{dz}{1+z^q}
     =\frac{(q-1)\pi}{q\sin(\pi/q)}a^{1/q}
$$
by the beta integral, giving the constant in (3).

**Theorem (for review).** For $0<c\le1/5$ fixed and $b=\lceil cL\rceil$,
$$
   \Pr\{\tau_b>t_{N,b}(x)\}\ \longrightarrow\
                  \exp\{-D(\lambda a_c)e^x\}.                      \tag{4}
$$
In fact remove every drop immediately on reaching or crossing $b$. The number removed by this time converges in law to a Poisson variable of mean $D(\lambda a_c)e^x$. Removal does not change the first hit.

The proof uses a time change to isolate monomer depletion, then counts disjoint collision histories. Under a Laplace tilt the independent collector moves rapidly through small masses. Each extra ancestral seed costs a factor of order $L^{-q}$ but can save a step worth order $L^q$. This selects precisely the input $w=\lambda a_c$ in (2). We bound the contributions of late mergers by summing over their two daughter histories backward from the merger.

\newpage

## 5. A convergent genealogy series

In (2) the power of $w$ records the number $r$ of ancestral seeds. Write
$$
 B_j(v)=\sum_{1\le r\le j/2} d_{j,r} W_j w^r
                        \frac{v^{j-r-1}}{(j-r-1)!},\qquad
 D_j(w)=\sum_r d_{j,r}w^{r-1}.
$$
All coefficients are nonnegative. Set missing coefficients to zero. Substitution gives $d_{2,1}=1$ and
$$
 d_{j,r}=d_{j-1,r}
  +\sum_{\substack{i+l=j,\ i>l\ge2\\a+b'=r}}
     \frac{K(i,l)W_iW_l}{W_j}
     \binom{j-r-2}{l-b'-1} d_{i,a}d_{l,b'}.                      \tag{5}
$$
Sum only over admissible positive ancestor counts, denoting the second by $b'$ to distinguish it from the target mass. There is no equal-mass contribution. The binomial counts interleavings of two time orders. In particular $D_j$ increases weakly, and
$$
 D_4=1,\qquad D_5=1+w\frac{K(3,2)}{k_3 k_4}>1.
$$
The gain-only calculation first differs from a single collector when a trimer meets a dimer. Giving dimers a positive rate of merging with one another would change the correction.

For an upper bound on any binomial in (5) take $\binom{j-4}{l-2}$. This follows by increasing the two lower counts of events $i-a-1,l-b'-1$ separately to $i-2,l-2$. Call the resulting weight including $K W_i W_l/W_j$ but excluding the two $d$ factors $A_{i,l}$.

\newpage

## 6. Control of the smaller input

For integers $i>l\ge2$, $j=i+l$, there are absolute constants such that
$$
 A_{i,l}\le C i^{-q} l^q e^{C l^{2/3}} 2^{-(q-1)(l-2)}.             \tag{6}
$$
To see this, $K(i,l)\le4 i^q$. For $m\ge2$ we have
$$
 m^q\le k_m=m^q(1+m^{-1/3})^2(1-m^{-2/3})
                      \le m^q e^{2m^{-1/3}}.
$$
For the lower bound the factor $(1+x)^3(1-x)$ increases and then decreases on $[0,2^{-1/3}]$, and at the right endpoint exceeds one.

Cancel $W_i$ in the weight. The factor $K(i,l)/k_i$ is bounded by four; the remaining quotient is at most
$$
 e^{C l^{2/3}}\left(\frac{(l-1)!\,i!}{(j-1)!}\right)^q .
$$
With $B=\binom{j-1}{l-1}$ the numerator binomial from §5 is at most $\binom{j-2}{l-2}=B(l-1)/(j-1)$. Also $B\ge[(j-1)/(l-1)]2^{l-2}$ by the product formula since $i>l$. Combining gives (6).

In particular for every $\rho<2^{q-1}$ with $\rho>1$ one has
$$
                 A_{i,l}\le C_\rho\, i^{-q}\rho^{-l}.
$$
The decay in $l$ will allow a small exponential loss. Both this exponential margin and the summability of $i^{-q}$ matter below.

\newpage

## 7. Boundedness for every finite seed parameter

Fix $w>0$ and abbreviate $D_j=D_j(w)$. By (5),
$$
       0\le D_j-D_{j-1}
             \le w\sum_{i+l=j,\ i>l\ge2} A_{i,l}D_iD_l .             \tag{7}
$$
First $D_j\le C B^j$ for some finite $B>1$: bound $A$ by a constant and majorize coefficientwise by the power series $Y=z^2+zY+CwY^2$ with $Y(0)=0$, analytic near zero.

Take $1<\rho<2^{q-1}$. If $D_l\le C B^l$, choose $B'>1$ with $B/B'<\rho$. In (7) divide by $(B')^j$ and bound $D_i/(B')^i$ by its previous maximum. Since $i>j/2$ the resulting multiplier is at most
$$
             1/B'+C' j^{-q}\sum_{l\ge2}(B/(B'\rho))^l .
$$
It is eventually below one. Hence $D_j\le C''(B')^j$. Iterating finitely many times, decreasing by a factor strictly between one and $\rho$ when needed, gives a bound with base below any prescribed number greater than one.

Now choose the base below $\rho$. Since $D_i\le D_{j-1}$, (7) yields
$$
                  D_j\le(1+C_w j^{-q})D_{j-1}.
$$
Thus $1<D(w)<\infty$ for all $w>0$, using §5 for strictness. In particular the convergence is uniform for $w$ in a bounded positive range by coefficient positivity and the same estimates at its upper endpoint. The extension at $w=0$ has value one. This also proves that summing over arbitrarily many ancestors in (2) defines an unambiguous correction.

\newpage

## 8. The fast reference path

Consider $b/L\to c\in(0,\infty]$. Write $T_j=\sum_{m=2}^{j-1}E_m/k_m$. For a Laplace parameter $s>0$, set
$$
 p_j(s)=\mathbb E e^{-sT_j}=\prod_{m=2}^{j-1}\frac{k_m}{s+k_m}.
$$
Tilt the reference law by $e^{-sT_b}/p_b(s)$. Under the new law the waits are independent exponentials of rates $s+k_m$. Define
$$
 t_s=\sum_{m=2}^{b-1}\frac1{s+k_m},\qquad
 V_s=\sum_{m=2}^{b-1}\left(\frac{s}{s+k_m}\right)^2 .
$$
These are the tilted mean of $T_b$ and variance of $sT_b$, respectively.

For $s/L^q\to a\in(0,\infty)$ we have
$$
 \frac{-\log p_b(s)-s t_s}{L}\to J_c(a),\quad
 \frac{s t_s}{L}\to\int_0^c\frac{a\,dy}{a+y^q},\quad
 \frac{V_s}L\to\int_0^c\left(\frac{a}{a+y^q}\right)^2dy.             \tag{8}
$$
These are Riemann sums since $k_m/m^q\to1$. For $m\le L$ the summands are bounded by $C(1+\log(L/m))$, and for $m>L$ by $C(L/m)^q$, so the endpoints are controlled by integral comparisons even for the larger threshold. All three limits are finite and strictly positive.

We need the probability of a rare fast path to relative precision, including its factor of order $L^{-1/2}$ after tilting. For clarity we give the density argument.

\newpage

## 9. A local limit at the tilted mean

Put $h_m=s/(s+k_m)$. The centered, normalized tilted variable $(sT_b-st_s)/\sqrt{V_s}$ has characteristic function with modulus
$$
            \prod_{m=2}^{b-1}(1+h_m^2 u^2/V_s)^{-1/2}.
$$
At fixed $u$ the characteristic function tends to $\exp(-u^2/2)$ by Taylor expansion of its logarithm, since $\sum h_m^3\le V_s\asymp L$. For at least a constant times $L$ terms, $h_m$ is bounded away from zero. Thus the modulus is at most $(1+C_1 u^2/L)^{-C_2 L}$, dominated for large $L$ by a fixed integrable function (use monotonicity of $(1+y/L)^L$). Fourier inversion gives uniform convergence of the normalized densities to the normal density.

These conclusions hold after deleting any fixed number of initial waits, shifting the mean by $O(1)$ in $sT_b$ units. They also hold at the old center plus any bounded displacement in those units. More precisely the density of $sT_b$ is everywhere $O(1/\sqrt{V_s})$ and at $st_s+O(1)$ is asymptotic to $1/\sqrt{2\pi V_s}$. The same estimates there persist if the deleted terms are replaced independently by any tight family in the scaled units, by conditioning.

Untilting and integrating the density at $st_s+h-z$ against $e^{-z}$ for $z\ge0$, we get for fixed $h\in\mathbb R$
$$
         F_b(t_s+h/s)
              \sim\frac{p_b(s)e^{s t_s+h}}{\sqrt{2\pi V_s}} .       \tag{9}
$$
Indeed dominated convergence applies after multiplying the density by $\sqrt{V_s}$. The same proof permits any converging sequence of shifts.

\newpage

## 10. Where to place the tilt

Choose $s=s_N$ so $t_s=t=t_{N,b}(x)$ as defined by (1). For large $N$ this exists, is unique, and
$$
        s/L^q\to a_c,\qquad t\asymp L^{1-q},\qquad
             M F_b(t+h/s)\to e^{x+h}.                              \tag{10}
$$
Indeed for $s=a L^q$, (8)–(9) give $L^{-1}\log(M F_b(t_s))\to 1-J_c(a)$. Bracket $a_c$ by positive numbers on either side and use strict decrease of $t_s$ and strict increase of $F_b$. This justifies using (9) for the selected sequence as well. In particular $s M/N\to\lambda a_c$. The scale $1/s$ matters for passage times.

For the proof of (4) now fix $0<c\le1/5$. Then for all large $N$,
$$
             \max_{2\le m\le2b} k_m/s\le 1/10.                    \tag{11}
$$
To check, $J_1(a_c/c^q)=1/c\ge5$, whereas
$$
 J_1(32)\le\int_0^1 [\log 33-q\log y]\,dy=\log 33+q<5.
$$
Hence $a_c/c^q>32$. The maximum $k_m/b^q$ tends to $2^q$ by the power asymptotic, and $2^q/32<1/10$. This convenient restriction leaves room for the exponential margin in §6. It is not a proposed boundary of validity for the extreme law.

\newpage

## 11. Monomer time and bath depletion

Use the removal version in §4. If $m_1(t')$ monomers remain at physical time $t'$, let
$$
   u(t')=\int_0^{t'} f(v)\,dv,\qquad f=m_1/N .
$$
All nonmonomers are descendants of initial seeds. At most $M$ drops in total are active nonmonomers or already removed, each of mass at most $2b$. Consequently $1-\delta_N\le f\le1$ deterministically with $\delta_N=2bM/N=o(1)$. In monomer time each active nonmonomer grows by one at rate $k_i$, and two active nonmonomers merge with rate between
$$
              K(i,l)/N,\qquad K(i,l)/[N(1-\delta_N)].
$$
This is the statewise change of exponential holding rates. The monomer count is known from the history of unit increases. No monomers collide with one another.

The deterministic estimate alone would not suffice to replace the clock in (10). Let $Y$ count the combined mass of active nonmonomers and removed drops. In physical time only unit increases change $Y$, with total rate
$$
        f\sum_{\rm active} k_i\le C b^{q-1}Y .
$$
Thus $\mathbb E Y(t')\le2M\exp(C b^{q-1}t')$ by Gronwall. Since $N(1-f)\le Y$, (10) gives
$$
       s\,\mathbb E[t-u(t)]\le C st M/N=O(L^{1-q})=o(1).             \tag{12}
$$
We can therefore use deterministic monomer times $t+h/s$ in the analysis and transfer to physical time by a monotonicity squeeze. This argument does not require independence of the clock and the first hitting event.

\newpage

## 12. Free history measures

We count possible genealogies, keeping monomer waiting factors exactly, at first ignoring all competing **nonmonomer** clocks. The following are positive weights, not probabilities. Write $\eta$ for a variable seed concentration with $\eta s\to w>0$.

For exact mass $j$ define an arrival measure $Q_j$ and occupation function $R_j$ in monomer time $v$:
$$
 \begin{aligned}
 Q_2&=\delta_0,\qquad
 R_j(v)=\int_{[0,v]} e^{-k_j(v-u)}Q_j(du),\\
 Q_j(dv)&=\left[k_{j-1}R_{j-1}(v)+
    \eta\sum_{i+l=j,\ i>l\ge2} K(i,l)R_i(v)R_l(v)\right]dv,
              \qquad j\ge3 .
 \end{aligned}
$$
The first term of $Q_j$ for $j\ge3$ is a unit increase, the second a merger. Unit increases use no external seed. Each merger adds one factor $\eta$; a tree with $r$ initial seeds has $r-1$ such factors. At a merger, the larger input distinguishes its two children; equality has zero rate. Thus no factor two occurs. The branches carry all time orders by independent integration up to the joining time.

The terminal arrival measure for reaching or passing $b$ is
$$
 Q_* = Q_b+\eta\sum_{\substack{b>i>l\ge2\\i+l>b}}
                     K(i,l)R_i(v)R_l(v)\,dv .                      \tag{13}
$$
All proper subtrees are subthreshold. The second term includes strict overshoots; it will be small in the limit, not assumed absent.

The relation between these weights and **actual** factorial moments will be justified in §18. First we evaluate (13).

\newpage

## 13. Normalization and finite subtrees

Write hats for Laplace transforms at $s$ and define $Z_j=\widehat Q_j/p_j(s)$ with $p_j$ from §8. Then
$$
 \widehat R_j=\frac{\widehat Q_j}{s+k_j},\qquad
 Z_2=1,\quad
 Z_j-Z_{j-1}
   =\sum_{i+l=j,\ i>l\ge2}
       \frac{\eta K(i,l)}{p_j(s)}
       \int_0^\infty e^{-sv}R_i(v)R_l(v)\,dv .                     \tag{14}
$$
The unit-increase part gives exactly $Z_{j-1}$.

Expand $R_j$ in histories. The number of mergers for $r$ seeds is $r-1$ and the number of unit increases is $j-2r$, for a total of $j-r-1$ events. On removing all monomer waiting exponentials one obtains (2) with initial value one and extra factor $\eta$ at each merger. In particular
$$
 R_j(v)\le W_j\sum_r d_{j,r}\eta^{r-1}
                     \frac{v^{j-r-1}}{(j-r-1)!}.                  \tag{15}
$$
This also follows by direct induction. For fixed $j$, upon writing $v=y/s$ all the waiting exponentials tend to one at each fixed $y$. Hence
$$
        s^{j-2} R_j(y/s)\longrightarrow B_j(y)/w .
$$
Dominated convergence with (15) after multiplication by $e^{-y}$, and $(s+k_j)/p_j(s)\sim s^{j-1}/W_j$, give
$$
                         Z_j\to D_j(w).                            \tag{16}
$$
This calculation is only for fixed mass. We next bound the higher-mass contributions uniformly.

\newpage

## 14. A bound for tilted merger times

For an integer $p\ge0$,
$$
 \int_0^\infty v^p e^{-sv}R_i(v)\,dv
           \le \widehat R_i\ \frac{(i-1)^{\overline p}}{s^p},       \tag{17}
$$
using a rising factorial with value one for $p=0$. For each fixed ordering of events and fixed tree, scale event times by the observation time $v$. The domain becomes fixed, giving a factor $v^{i-r-1}$ for a tree with $r$ seeds. The remaining waiting exponentials have product $\exp(-v A)$ for a nonnegative $A$ depending on the scaled times. Integrating in $v$ thus gives the moment ratio of a gamma variable with shape $i-r$ and rate $s+A$. This is bounded by the right-hand multiplier in (17).

Use (15) on the smaller branch of (14), and (17) for the larger. For a term with $b'$ seeds on the smaller branch take $p=l-b'-1$. Then $(i-1)^{\overline p}/p!=\binom{i-2+p}p\le\binom{j-4}{l-2}$. The remaining Laplace ratio is
$$
 \frac{p_i(s)}{(s+k_i)p_j(s)}
       =\frac{W_i}{W_j}\prod_{m=i+1}^{j-1}(s+k_m).
$$
The product contains $l-1$ factors. Together with the factor $\eta^{b'}s^{-p}$ the powers of $s$ give $(s\eta)^{b'}$ after the $s$ factors are taken out. Therefore each summand on the right of (14), for $j\le2b$, is bounded by
$$
         Z_i\, A_{i,l}\,(1.1)^{l-1}\,(s\eta)\,D_l(s\eta)           \tag{18}
$$
by (11). In particular this accounts for branches which have themselves already merged many times.

\newpage

## 15. Summable cost of the last merger

Since $2^{q-1}>1.1$, take $\rho>1.1$ in §6. Equations (14), (18) and §7 give for all $3\le j\le2b$
$$
    0\le Z_j-Z_{j-1}\le C j^{-q} Z_{j-1},\qquad
    \sup_{j\le 2b} Z_j\le C' .
$$
Here $Z_i\le Z_{j-1}$, and the $D_l$ are bounded at a common upper bound for $s\eta$. The constants may depend on the fixed parameters. Thus the total normalized weight of increments with $j>J$ is $O(J^{1-q})$ uniformly.

There is a useful precise interpretation. For histories ending at $b$ exactly, take the mass $j$ just after the **last** nonmonomer merger. From there only unit increases follow on the final branch. The Laplace weight of this part of $Q_b$, divided by $p_b(s)$, is $Z_j-Z_{j-1}$: each further unit increase contributes exactly $k_m/(s+k_m)$. Histories with no merger give one. Equivalently the normalized sum with last merger no later in mass than $J$ is $Z_J$ for $2\le J\le b$, including the histories with no merger.

Overshoots in (13) involve terminal mergers of mass $j>b$. Their normalized Laplace weight is bounded by
$$
              \sum_{j=b+1}^{2b}\frac{p_j(s)}{p_b(s)}(Z_j-Z_{j-1})
                    \le C b^{1-q}.
$$
This upper bound can include events forbidden by prior removal, which is harmless. What is needed is a corresponding estimate for the probability of arriving by an actual time. A plain exponential Markov inequality would lose the factor $\sqrt L$ from (9).

\newpage

## 16. Recovering the small probability

Fix a history contributing to (13), including a total chronological ordering of all its events. Write $j_f$ for its final mass and $r$ for its number of seeds. There are $m=j_f-r-1\ge b/2-1$ events. Between consecutive events (also from time zero to the first) the active masses in the history are fixed. Write $H_d$ for the sum of their monomer rates in interval $d$. Their total current mass is at most $2b$, so
$$
             0\le H_d\le C(2b)^q .
$$
The free history density in the successive waiting intervals $v_d\ge0$ is a constant times $\prod_{d=1}^m e^{-H_d v_d}dv_d$. Indeed the final time is the event of arrival, with no subsequent survival. The change of variables from ordered times has unit Jacobian.

Consequently after tilting by $e^{-s\sum v_d}$ and normalizing, the waiting intervals are independent exponentials of rates $s+H_d$. In $s$ units the means lie between a fixed positive number and one by (10). As in §9, the density of the sum in these units is bounded everywhere by $C/\sqrt b$: integrate the characteristic-function bound $(1+C_1 u^2)^{-m/2}$, or rescale by $\sqrt m$ first.

This remains true for any mixture of these tilted laws. For any collection of complete ordered histories of total measure $Q$ and $T=t+h/s$ with fixed $h$, undoing the tilt gives
$$
 Q([0,T])\le \widehat Q(s)e^{sT} C/\sqrt b .
$$
Divide by (9) to bound the probability-scale ratio $Q([0,T])/F_b(T)$ by a constant times $\widehat Q(s)/p_b(s)$. Thus all discarded contributions in §15 cost at most $O(J^{1-q})$ in that ratio for $J\le b$.

\newpage

## 17. Exact time asymptotic for the free histories

Keep the histories with no merger or last merger at mass at most $J$ fixed, hitting $b$ exactly. Write their terminal measure as $Q_{\le J}$. They pass through mass $J$ and then add only monomers. Thus this measure is a convolution of $Q_J$ with the independent monomer waits at masses $J,\ldots,b-1$. Its tilt normalizes to the convolution of the separately tilted laws. The $Q_J$ factor is tight in $s$ units by the waiting-interval calculation of §16 (at most $J$ intervals, each mean at most one; use an atom at zero if $J=2$).

By §9 the density estimate at the tilted center is then the **same to relative error tending to zero** as for the reference process. For any sequence with $\eta s\to w>0$ this gives
$$
 \frac{Q_{\le J}([0,T])}{F_b(T)}
             =(1+o(1))Z_J\longrightarrow D_J(w).
$$
Using the tail estimate in §16 and letting $J\to\infty$ proves
$$
                 M Q_*([0,t+h/s])\longrightarrow
                            e^{x+h}D(w).                            \tag{19}
$$
The same conclusion holds for $Q_{\le J}$ with $D_J$ in place of $D$ for fixed $J$. In particular no uncontrolled summation of pointwise large-deviation estimates is required.

What remains is the dependence caused by the common bath and by potential interactions of a successful tree with competitors. In using (19) we must also exclude two putative histories that count the very same seed twice.

\newpage

## 18. Comparing whole forests to the finite system

Let $X(T)$ count removals by monomer time $T=t+h/s$. Its falling factorial of order $p$ counts ordered lists of $p$ distinct removals. Each has a unique tree of seed ancestors, disjoint from all the others because removed drops leave the system. Label the initial seeds distinctly. In a chosen forest with $r$ leaves there are $(M)_r$ injective labelings, using falling factorial notation. The $p$ roots are ordered, and the children at each merger are distinguished by their masses, so a surviving forest is counted exactly once. Monomer identities have already been summed in passing to unit-increase rates.

For a specified labeled forest, run the outside population with its own transitions between prescribed events of the marked lines. Update the bath at each prescribed event. In monomer time the rates for transitions involving the marked lines are:

- $k_i$ for each unit increase on a marked line of mass $i$;
- $K(i,l)/(N f)$ for a merger of a marked line with another active nonmonomer, marked or not.

For the chosen history, insert the rate of each prescribed event at its time and require no other transition involving the marked lines until their removal. The density is the outside expectation of this product times the survival exponential of the integrated total marked-event hazard. This follows directly by multiplying exponential holding densities over all ordered events: the factors for outside-only transitions, including their own survival, sum to a probability law given the forced schedule. Forced events do not depend on any availability of outside nonmonomers and the monomer supply never runs out. No constraint is imposed on outside removals.

The monomer survival factors in this formula are precisely those in §12. The **additional** survival factor is between $\exp(-CrT)$ and one. Indeed each marked line sees at most $M$ nonmonomers of mass below $b$, and its merger hazard is at most $C M b^q/[N(1-\delta_N)]=O(1)$. This includes possible premature mergers between lines of the same tree.

\newpage

## 19. Poisson limit and physical time

In §18 there are $r-p$ prescribed nonmonomer mergers. Their rates contribute factors $1/(N f)$ in addition to $K$. For an upper bound use
$$
          (M)_r [N(1-\delta_N)]^{-(r-p)}
                 \le M^p \eta_+^{r-p},\qquad
          \eta_+=\frac M{N(1-\delta_N)} .
$$
For a lower bound keep only forests from $Q_{\le J}$, so $r\le pJ$. Use $1/N$ for each merger factor and $(M)_r\ge M^r(1-O_{p,J}(1/M))$. Set $\eta_-=M/N$. The survival bound is then $1-o(1)$ since $T\to0$.

Integrating the inequalities, with the superscript denoting the value of $\eta$ used, gives
$$
 (1-o(1))\big[M Q_{\le J}^{-}([0,T])\big]^p
 \ \le\ \mathbb E (X(T))_p \ \le\
          \big[M Q_*^{+}([0,T])\big]^p .
$$
The free integrations factor by tree; all interleavings are allowed, ties being null. Both choices have $\eta_\pm s\to\lambda a_c$. By §17, taking first $N\to\infty$ and then $J\to\infty$ gives every factorial moment of a Poisson law of mean $D(\lambda a_c)e^{x+h}$. This implies convergence in distribution by the moment method, since ordinary moments are finite combinations of factorial moments and the Poisson law has an everywhere finite moment generating function.

For physical time $t$, with probability tending to one, $t-\epsilon/s\le u(t)\le t$ by (12). Bound the count at this random clock by counts at the two deterministic times and let $\epsilon$ decrease to zero. This proves the removal statement, hence (4) since zero removals means no first hit.

\newpage

## 20. What remains for the proposed threshold

For $b=\lceil\sqrt N\rceil$ the exact collector centering, tilted limit and scale (10) still hold with $c=\infty$. The times $t_{N,b}(x)$ are of order $L^{-1/3}$, whereas an order-one change in $x$ corresponds to times of order $L^{-4/3}$. The coefficient $a_\infty$ uses the full range of masses in the tilted clock. Equation (16) also still identifies the fixed-mass correction in the free histories if $\eta s\to \lambda a_\infty$.

The remaining steps cannot be inferred by letting the constant $c$ grow in (4):

- The estimate (11) breaks down. The product in §14 can be enormous. Even for a single successful collector the number of encountered nonmonomers after it becomes large need not be small. Discarding every such collision in a likelihood comparison could lose nearly all of the probability.
- Neither the deterministic depletion estimate nor the Gronwall bound of §11 gives a useful clock error at the larger threshold. The latter bound uses the worst active mass at every time.
- When two growing drops meet after one has already grown large, their combined future is shared. An estimate on one marginal history does not by itself imply the claimed no-hit probability.

A possible route is to match rare histories near onset to a second growth stage where jumps larger than one must be retained, yet their total change to the time of arrival may be negligible. The accuracy needed is $o(1/s)$ in a suitable sense for the **earliest** arrivals. We do not claim a finite number of seed ancestors at the larger threshold. It is their proposed influence on timing, not their final number, that (3) describes.

\newpage

## 21. Checking the correction

For $\lambda=1$, the argument in (3) is $w=a_\infty\approx0.869348$. With $d_{j,r}$ from (5) the included ball-arithmetic calculation gives
$$
     4.28212<\sum_{r=1}^6 d_{250,r}w^{r-1}<4.28213.
$$
In particular $D(a_\infty)>4.28212$. This is a **lower bound** on the multiplier proposed for (3), not a bound on the probability of an actual cloud event without proving (3). Even the idealized interacting and independent predictions would differ appreciably.

We used three checks on the coefficients.

- A log-factorial calculation implements (5) through mass 250 with at most six seed ancestors. The one-seed coefficient must stay one.
- A separate 160-bit Arb calculation integrates (2) in ordinary powers with the full symmetric convolution divided by two. It uses the original difference of fall speeds, whereas the first calculation uses the equivalent cubic sum times the absolute radius difference. Truncating in ancestor number is exact for these coefficients since powers only add. The two methods agree within $10^{-10}$ on 1,494 entries.
- For masses up to 18, enumerate time orders forward from $r$ indexed seeds. At each event choose a single active position for a unit increase of weight $k_i$, or an unordered pair for a merger weighted by $K(i,l)$. Keep the multiplicities of choices even among equal sizes. On reaching one cluster of mass $j$, divide the summed weight by $r!W_j$. The $r!$ counts assignments to the distinct seed leaves in §18. This gives $d_{j,r}$: integrating the ordered times on $[0,v]$ would multiply by $v^{j-r-1}/(j-r-1)!$. We checked 102 entries, including zeros, against the second calculation.

\newpage

## 22. Small population checks

The program for a finite system uses the actual first hit, with no small-time approximation. For a subthreshold state $z$ write $r(z,z')$ for its rates, $R$ for their sum. Conditional on the next event, the Laplace transform of the hitting time at parameter $s>0$ satisfies
$$
       f(z)=\frac{\sum_{z'}r(z,z')f(z')}{s+R(z)}
$$
with value one on hitting. The recursion terminates since the total number of particles decreases at each event. We implement this in Arb using an explicit ordered list of nonmonomer masses, recovering the monomer count by conservation. A separate histogram generator, including the monomers, checks the result by solving the corresponding linear system. Its matrix exponential distinguishes passing strictly above $b$ from landing on it.

For example with $(N,M,b)=(50,4,8)$ we get 181 transient histograms. At physical time $0.2$ the numerical probabilities of exact arrival first, overshoot first and no hit yet are approximately
$$
                0.0554723,\qquad 0.0041482,\qquad 0.940380 .
$$
For the same example at transform parameter 5 the physical and monomer clock transforms are about $0.156717$ and $0.174996$. For all three populations tested we have $\beta=1-(b-1)M/N>0$. Up to the first hit the monomer fraction is at least $\beta$. Thus the transform in monomer time lies between the physical transforms at $s$ and $\beta s$. The program checks this sandwich and the generator agreement at nine parameter points and distinguishes the erroneous doubling of nonmonomer pair rates.

These small checks are for conventions, multiplicities, clock direction and overshoots. No extrapolation from them is used in the theorem.

\newpage

## 23. Related results and scope

**The rainfall model.** M. Wilkinson, [*Quantifying the Lucky Droplet Model for Rainfall*](https://doi.org/10.1007/s10955-022-03056-5), [preprint](https://arxiv.org/abs/2207.14084v1), Eqs. (7), (9)–(15), gives the settling kernel and analyzes a monomer-collector approximation. We use the actual unordered-pair dynamics with unit efficiency. For correlations of a different origin see T. Bätge, J. Zierenberg and M. Wilczek on [turbulence and intermittency](https://arxiv.org/abs/2601.09545v1).

**Runaway.** L. Malyshkin and J. Goodman, [*Stochastic Coagulation and the Timescale for Runaway Growth*](https://arxiv.org/abs/astro-ph/0004070v1), §2, Eq. (15), motivate a power of the logarithm by a single growing particle and approximate independence. Their kernels and runaway criterion differ from ours. Equation (3) tests a distributional correction to the independent prediction in a singular seeding regime.

**Gelation.** F. Rezakhanlou, [*Gelation for Marcus–Lushnikov process*](https://arxiv.org/abs/1306.3334v1), Theorem 1.6, gives a quantitative time bound under a lower bound by a sum of superlinear powers, impossible on our diagonal. I. Cristian, B. Niethammer and J. J. L. Velázquez, [arXiv:2506.11573v1](https://arxiv.org/abs/2506.11573v1), Eq. (1.3), Theorem 1.6 and Corollary 1.7, treat the vanishing diagonal for the deterministic coagulation equation. Our initial concentration measure tends to a single atom, their exceptional case.

**Large deviations.** M. Shi and W. Sun, [arXiv:2609.19017v1](https://arxiv.org/abs/2609.19017v1), Assumption 1, require dominance by a doubly sub-conservative function. With our mass states, such a bound at $(i,1)$ would grow at most linearly by repeated addition of one starting at two. This cannot dominate $k_i\sim i^{4/3}$.
