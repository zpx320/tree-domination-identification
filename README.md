# Equality in the domination–identification bound for trees

**Finite generation and critical structures**  
Research manuscript by **zpx320** · [Read the paper (PDF)](manuscript.pdf) · [LaTeX source](manuscript.tex)

Which trees attain equality in the domination–identification bound? For a tree $T$ on $n \ge 3$ vertices other than the four-vertex path $P_4$, Chakraborty, Foucaud, Henning and Lehtilä proved

$$
\gamma(T) + \gamma^{\mathrm{ID}}(T) \le n.
$$

Here $\gamma(T)$ is the minimum size of a vertex set that meets every closed neighborhood. An identifying code must also give every vertex a distinct intersection with the chosen set. Its minimum size is $\gamma^{\mathrm{ID}}(T)$. The two minima are taken independently. The authors asked which trees attain the bound in [Problem 2 of their paper](https://arxiv.org/html/2403.13172v3).

## Main results

The manuscript gives finite construction rules that generate every equality tree, of any order or degree, and only equality trees. For trees on at least five vertices, the explicit grammar uses **122 active labels and 1,906 productions**. The two smaller equality trees are the three-vertex path and the three-leaf star.

| Manuscript | Result |
| --- | --- |
| Sections 2–3 | A bounded repair argument proves finite generation. A separate relative-cost construction gives the explicit grammar. |
| Sections 4–5 | At any support vertex (a neighbor of a leaf), the deficit from equality is the sum of the branch weights minus a correction of zero or one. Equality trees split into those with a zero-weight support and those in which every support has weight one. The latter are called *critical*. |
| Section 6 | Rooted trees fall into exactly **65 classes** according to which rooted trees can be glued to them at the root to produce a critical tree. |
| Section 7 | At a critical interface, shortening a four-vertex end to a two-vertex arm can change an existing support weight only at distances **3, 4, 6 and 7** from the interface root. Each distance occurs. Removing the entire end can affect supports arbitrarily far away. |
| Section 8 | For the family built by attaching a short or long end at each vertex of a tree and subdividing selected original edges once, equality holds exactly when the subdivided edges form a matching. An equality tree in this family is critical exactly when that matching avoids the original leaves. |

## Verify the computational results

From the repository root, run the following command with Python 3.10 or later. The checks work offline using the standard library.

```sh
python verify.py
```

The verifier runs eight checks in a temporary copy. It checks the grammar witnesses and rule inequalities, rebuilds the quotient tables, verifies the exact propagation distances, and regenerates a distinguishing context for each of the 2,080 pairs of critical-classification states. The regenerated witness file must match the supplied file byte for byte. A successful run ends with `PASS: all eight verification commands passed.`

Appendix A of the manuscript explains the role of each computation. The repository includes the [verification script](verify.py), [proof programs and certificates](proofs/), [distinguishing witnesses](proofs/context_witnesses65.json), and [SHA-256 file manifest](SHA256SUMS).
