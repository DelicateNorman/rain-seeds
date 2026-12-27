# When is the first large drop produced?

[Problem and 23-page analysis](proof.pdf) · [Source](proof.md) · [Coefficient calculation](coefficients.py) · [History enumeration](histories.py) · [Finite populations](cloud.py) · [Development record](development.jsonl)

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers, including equal supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with searches, analysis, programming, checks and writing.

Section 3 proposes a limit law at a mass threshold of ceil(sqrt(N)), with the exact one-collector quantile as the clock. We do not have a proof for this threshold. The **partial theorem for review** in Section 4 covers ceil(c log N) for fixed 0 < c ≤ 1/5. In both cases the number of mass-two seeds is floor(λN/(log N)^(4/3)), in addition to N monomers. Every unordered pair is eligible. Excluding mergers between growing drops, or starting only with identical monomers, gives a different problem.

## Reproduction

Use Python with assertions enabled. Tested with Python 3.12.3 on Linux. From this directory, in a fresh environment:

~~~sh
python3 -m pip install numpy==2.5.5 scipy==1.18.1 python-flint==0.9.0
python3 -B coefficients.py
python3 -B histories.py
OPENBLAS_NUM_THREADS=1 python3 -B cloud.py
~~~

1. The normalized recursion uses logarithmic factorials and double precision. It gives approximately 0.86934767 for the large-threshold tilt constant and 12.3377088 for c = 1/5. Each displayed finite polynomial keeps only the first six ancestor counts. These computations are not estimates with an upper bound on the infinite tail.
2. The gain calculation in ordinary powers uses Arb with 160-bit working precision, including the argument (sqrt(8)/π)^(4/3). Check for the interval between 4.28212 and 4.28213 at mass 250. The program also enumerates all time orders up to mass 18 for one through six initial seeds, with explicit event multiplicities. It checks 102 ordered and 1,494 normalized comparisons and rejects three changes: counting pairs twice, a changed symmetry factor and an independent-collector value of one. Only the finite gain calculation and positivity are needed for the lower bound in §21.
3. The finite system uses absorbing first hits, not the gain-only recursion. It calculates Laplace transforms both from a backward particle recursion in Arb at 180 bits and from a double precision histogram generator. It tests the monomer clock bounds, checks the finite probability of overshoots by matrix exponentiation and rejects a doubled merger rate. See §22 for reference outputs. The finite cases use prescribed counts, not an asymptotic extrapolation.

For reviewers: the critical estimates are the uniform tail of the last merger mass in §§14–16, the factor per injective labeling in §18, and undoing the clock change at the extreme scale. Section 20 explains why these estimates do not directly settle the question.

## Provenance

See §23 for the sources, including the settling kernel and previous single-collector models. On 27 December 2026 UTC we checked arXiv, Crossref, DataCite, related papers citing the main sources in OpenAlex, and the Physics Commons catalog and issues. We did not find the proposed distributional correction in this seeding regime. The [development record](development.jsonl) contains timestamped technical excerpts, including public progress messages in Chinese, the actual draft inputs for all 23 sections, and [14 searches and checks](trace.jsonl) with output excerpts. It is not a full transcript. Unrelated work, private context and long outputs are omitted. Text aliases d27clp0, 1 and 5 refer to Bätge et al., Wilkinson and Malyshkin–Goodman; d27clb-14, d27cl3-0 and d27clf-0 refer to Cristian et al., Rezakhanlou and Shi–Sun.

To rebuild with Pandoc and TeX Live with newtx and sourcesanspro:

~~~sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
~~~

Text and data: CC BY 4.0. Code: Apache-2.0.
