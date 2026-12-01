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

The [first public manuscript and its source](https://github.com/zpx320/tree-domination-identification/tree/v1.0) are archived at `v1.0`. The [repository immediately before this revision](https://github.com/zpx320/tree-domination-identification/tree/before-constructive-revision) includes the subsequent README edits. To open the original version locally, run `git switch --detach v1.0`. Use `git switch main` to return.

## Citation

zpx320. *A Constructive Characterization of Trees Attaining Equality in the Domination–Identification Bound*. Research manuscript, 1 December 2026. When citing a computation, include the verified commit.
