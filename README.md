# Equality in the domination–identification bound for trees

Author: zpx320

[Read the manuscript (PDF)](manuscript.pdf) or download its [LaTeX source](manuscript.tex).

## Reproduce the finite proofs

From this directory, using Python 3.10 or later, run

```sh
python verify.py
```

The verifier uses the Python standard library, works offline, and runs the checks in a temporary directory. A successful run ends with `PASS`.

The [proofs directory](proofs/) contains the weighted grammar and its checker (Section 3), the critical quotient and distinguishing witnesses (Section 6), the propagation checks (Section 7), and the family and arm-table checks. The verifier rebuilds both quotient tables and compares the regenerated distinguishing witnesses with the supplied certificate.
