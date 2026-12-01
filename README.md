# Two Necessary Conditions for Solutions to Erdős Problem 307

**JA Royce (Shentu Jinhui)** · Working manuscript · December 1, 2026

[Read the paper (PDF)](Erdos307-Manuscript.pdf) · [LaTeX source](Erdos307.tex) · [Verification guide](VERIFICATION.md)

[Erdős Problem 307](https://www.erdosproblems.com/307) asks whether there are two finite sets of primes $P$ and $Q$ whose reciprocal sums have product one. The paper proves two necessary conditions for such a pair.

1. If $P\cup Q$ contains only odd primes, it contains at least **1,414 distinct primes**.
2. If $P\cup Q$ contains exactly **61 distinct primes**, it contains **every prime up to and including 139**.

The existence of a solution remains open.

## Reproducing the results

From the repository root, run the two short checkers with Python 3.10 or later. Both use the standard library.

```sh
python3 check_odd.py
python3 check_witness.py
```

[check_odd.py](check_odd.py) verifies the reciprocal-sum bounds and the 326-row certificate used to rule out an all-odd support of size 1,412. [check_witness.py](check_witness.py) verifies one worked example for the second result, the exclusion of core 36,793 in the branch omitting 139.

Reproducing the full 61-prime result also requires the branch computations in the round 11 archive. The [verification guide](VERIFICATION.md) gives separate commands for checking saved records and for rerunning the underlying searches. The largest production searches still await a complete independent rerun.

| Download | Contents |
| --- | --- |
| [Four-file verification supplement](archive/Erdos307-Verification.zip) | LaTeX manuscript, both Python checkers and the verification guide. |
| [Complete round 11 computation archive](archive/Erdos307-round11.zip) | 1,599 files from rounds 1–11, including enumeration programs, branch records and audit scripts. |

The SHA-256 digest of the complete round 11 ZIP is `969ead09cb9d91dc0197a0709874de339cf5930cb9587ce8cebcb037b3943bfa`. It matches the digest printed in the paper.
