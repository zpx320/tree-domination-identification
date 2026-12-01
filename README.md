# A Constructive Characterization of Trees Attaining Equality in the Domination–Identification Bound

Research manuscript by **zpx320**, 1 December 2026 · [Read the paper (PDF)](manuscript.pdf)

Which trees attain equality in the domination–identification bound? For a tree $T$ on $n \ge 3$ vertices other than the four-vertex path $P_4$, Chakraborty, Foucaud, Henning and Lehtilä proved

$$
\gamma(T) + \gamma^{\mathrm{ID}}(T) \le n.
$$

Here $\gamma(T)$ is the minimum size of a vertex set that meets every closed neighborhood. An identifying code must also give every vertex a distinct intersection with the chosen set. Its minimum size is $\gamma^{\mathrm{ID}}(T)$. The two minima are taken independently. The authors asked which trees attain the bound in [Problem 2 of their paper](https://arxiv.org/html/2403.13172v3).

## Main results

| Result | Statement and scope |
| --- | --- |
| Constructive characterization | Starting from the three-vertex path, attaching admissible pendant paths of one, two or three vertices generates exactly the equality trees. Each length is necessary in this model. |
| Root-preserving reduction | In every equality tree of order at least six, a removable path can avoid any prescribed vertex and leave an equality tree of order at least five. |
| Sharp local tests | On equality trees the least radii of the ordinary rooted balls determining the three attachments are 15, 12 and 17, respectively. |
| Critical shortening | For a critical tree with a specified support edge, two explicit local configurations determine when shortening destroys criticality. The least radius is six from the external attachment vertex. |
| Decorated skeletons | The paper gives structural equality tests for matching subdivisions with pendant ends and for mixed leaf clusters. |

## Verification

Run `python verify.py` from the repository root with Python 3.10 or later. All checks use the standard library. The verifier copies the [programs and certificates](proofs/) to a temporary directory and checks the finite grammar, rooted quotients, reductions, locality witnesses, critical obstructions and skeleton families. Appendix C.2 identifies the checks supporting the revised paper. File hashes are in [SHA256SUMS](SHA256SUMS).

## Versions

**29 November 2026 — first public version ([v1.0](https://github.com/zpx320/tree-domination-identification/tree/v1.0)).** The original manuscript characterized all equality trees by a finite labeled grammar. For trees of order at least five, the grammar has 122 active labels and 1,906 productions. The paper also identified exactly 65 equivalence classes for criticality under rooted-tree gluing.

**1 December 2026 — constructive revision.** Building on that grammar, the revised manuscript shows how to generate every equality tree from the three-vertex path using just three unlabeled operations. Each operation attaches a pendant path of one, two or three new vertices. On an equality tree, the least radii needed to decide whether these attachments are allowed are 15, 12 and 17, respectively. The revision also describes two explicit obstructions to preserving criticality when shortening an end and adds an equality criterion for mixed leaf clusters.

The [snapshot immediately before the revision](https://github.com/zpx320/tree-domination-identification/tree/before-constructive-revision) includes the later README edits to the first version. To view the original release locally, run `git switch --detach v1.0`. Return to the current version with `git switch main`.

## Citation

zpx320. *A Constructive Characterization of Trees Attaining Equality in the Domination–Identification Bound*. Research manuscript, 1 December 2026. When citing a computation, include the verified commit.
