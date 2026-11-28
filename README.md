# Equality in the domination–identification bound for trees

**Finite generation and critical structures**  
Research manuscript by **zpx320** · [Read the paper (PDF)](manuscript.pdf) · [LaTeX source](manuscript.tex)

Which trees attain equality in the domination–identification bound? For a tree $T$ on $n \ge 3$ vertices other than the four-vertex path $P_4$, Chakraborty, Foucaud, Henning and Lehtilä proved

$$
\gamma(T) + \gamma^{\mathrm{ID}}(T) \le n.
$$

Here $\gamma(T)$ is the minimum size of a vertex set that meets every closed neighborhood. An identifying code must also give every vertex a distinct intersection with the chosen set. Its minimum size is $\gamma^{\mathrm{ID}}(T)$. The two minima are taken independently. The authors asked which trees attain the bound in [Problem 2 of their paper](https://arxiv.org/html/2403.13172v3).

## Main results

| Result | Statement and scope |
| --- | --- |
| General finite generation | A bounded repair argument gives finite acceptance and reversible generation for all equality trees; no degree or order bound is imposed. |
| Concrete zero-deficit grammar | For trees of order at least five: 122 active labels, 1,906 productions, 89 accepting root labels. The small equality trees $P_3$ and $K_{1,3}$ are included separately. |
| Two equality mechanisms | The support-vertex identity $\delta(T)=W_s-\varepsilon_s$ yields the disjoint classes $\mathcal Z$ (some support weight zero) and $\mathcal K$ (all support weights one). |
| Exact critical index | Exactly 65 classes, including the rejecting class, for the Boolean observation of membership in $\mathcal K$ under arbitrary single-root gluing. |
| Terminal propagation | At a critical exit, replacing a two-vertex arm by a four-vertex terminal, or conversely, can change old support weights at exactly the possible distances $3,4,6,7$ from the exit root. Entire-terminal deletion has unbounded influence. |
| Arbitrary skeletons | For the specified decorated-skeleton family, $\delta(T)=\lvert D\rvert-\tau(D)$: equality holds exactly when the subdivided edges $D$ form a matching; criticality additionally requires avoiding the leaves of the original skeleton. |

## Verify the computational results

From the repository root, run the following command with Python 3.10 or later. The checks work offline using the standard library.

```sh
python verify.py
```

The verifier runs eight checks in a temporary copy. It checks the grammar witnesses and rule inequalities, rebuilds the quotient tables, verifies the exact propagation distances, and regenerates a distinguishing context for each of the 2,080 pairs of critical-classification states. The regenerated witness file must match the supplied file byte for byte. A successful run ends with `PASS: all eight verification commands passed.`

Appendix A of the manuscript explains the role of each computation. The repository includes the [verification script](verify.py), [proof programs and certificates](proofs/), [distinguishing witnesses](proofs/context_witnesses65.json), and [SHA-256 file manifest](SHA256SUMS).

## Citation

zpx320. *Equality in the domination–identification bound for trees: finite generation and critical structures*. Research manuscript, 2026. [GitHub repository](https://github.com/zpx320/tree-domination-identification).

When citing a computational result, please include a link to the exact commit you verified.
