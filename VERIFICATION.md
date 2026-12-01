# Verifying the two necessary conditions

The first result concerns a solution whose support consists entirely of odd primes. It must use at least 1,414 distinct primes. The second result concerns a solution with exactly 61 distinct primes. Every prime through 139 must occur among them. The first result has a short, self-contained certificate. The second uses a sequence of finite exhaustive computations. Neither result decides whether a solution exists.

## Files and environment

The supplementary readers' programs are `check_odd.py` and `check_witness.py`. The complete research archive is a ZIP file of 23,591,898 bytes whose SHA-256 digest is

```text
969ead09cb9d91dc0197a0709874de339cf5930cb9587ce8cebcb037b3943bfa
```

The digest identifies the original ZIP independently of the name used to download it. The following commands assume a POSIX shell, Python 3.10 or later, Node.js 18 or later, and, for the native searches, a C++17 compiler named `c++` with 128-bit integer support. Keep Python assertions enabled. First run the supplementary programs in their directory.

```sh
python3 check_odd.py
python3 check_witness.py
```

To unpack the original archive, place it in the current directory and run the following block from a directory that has no `certificate-tree` subdirectory. It checks the hash before extraction and prints the paths to the eleven original research reports in chronological order. The paths printed for rounds 2–11 identify the corresponding reports even on a system that displays their titles in the original language.

```sh
python3 - <<'PY'
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

digest = "969ead09cb9d91dc0197a0709874de339cf5930cb9587ce8cebcb037b3943bfa"
matches = [p for p in Path.cwd().glob("*.zip")
           if p.stat().st_size == 23591898 and sha256(p.read_bytes()).hexdigest() == digest]
if len(matches) != 1:
    raise SystemExit("Place exactly one copy of the original research ZIP in this directory.")
target = Path("certificate-tree")
target.mkdir()
with ZipFile(matches[0]) as archive:
    assert archive.testzip() is None
    reports = [n for n in archive.namelist()
               if "/" not in n and n.endswith(".md") and not n.isascii()]
    assert len(reports) == 11
    archive.extractall(target)
    for i, name in enumerate(reports, 1):
        print(f"Round {i:2d}  {target / name}")
PY
cd certificate-tree
```

Run the remaining commands from this extracted directory. Several older verifiers refresh derived files, so retain the original ZIP when making comparisons.

## The all-odd bound

`check_odd.py` verifies the bound on the largest prime in a hypothetical 1,412-element support, the 1,174 compulsory odd primes, and all 643 optional primes using exact arithmetic. It checks that the 326 selected Legendre-symbol equations have fixed product −1 and that every optional prime contributes +1. This certifies an inconsistent system for every possible selection of the 238 extra primes. Each of the two sides contains an odd number of primes, so the total is even. The reciprocal mass of the first 1,411 odd primes is below 2. Together these facts give the lower bound 1,414. The original archive can also regenerate the row relation by elimination.

```sh
python3 odd1412.py --regenerate
```

## The 61-prime bound

Let *y* be the largest prime in the union, and call the other 60 primes its core. The missing-prime cases are processed in increasing order. An omission case may use the previously forced prefix. Core identifiers are local to a particular omitted prime and ordering. In particular, a core from the 137 branch with a given number is a different input from a core with that number in the 139 branch.

| First omitted prime | Where to start in the extracted archive | Checkpoint |
| --- | --- | --- |
| At most 73 | Round 2 report, section 3 | The sum of reciprocals of the first 62 primes, less 1/73, is below 2. |
| 79, 83, 89, 97, 101, 103, 107 | `level61_mandatory.js`, `level61_107.js` | Finite support-sign systems are inconsistent. For 107, one core with unbounded *y* is excluded separately by parity or a Jacobi symbol. |
| 109, 113 | `level61_109.js`, `level61_113.js`, `level61_exception.cpp`, `level61_stage_window.py`, `level61_stage_a.cpp` | The 109 branch closes directly. For 113 the bounded search and 49 of 50 dense cores close first. The remaining core uses complementary low- and high-tail searches. |
| 127 | `r4_127_dense_witnesses.py`, `r4_127_ec.py`, `r4_127_finite_audit.py`, `r4_127_large.cpp`, `r5_round_check.py` | Round 4 reduces the branch to 118 named cores. Round 5 covers all 118, including the 72 in the common partition search. |
| 131 | `r5_next131.py`, `r5_131_finite.py`, `r5_131_dense_low.py`, `r6_round_check.py` | The 1,382 inherited cores close via 930 whole-core exclusions and 452 low/high joins. At the high end, 609,584,494 window matches give zero modular survivors. |
| 137 | `r6_round_check.py`, `r7_archive/verify_r7.py`, `r8_union.py`, `r9_audit.py` | Counts of unresolved dense cores fall from 27,819 to 3,627, 985, 797, then 0. Of the final 797, 83 have individual certificates and 714 use a common partition search. |
| 139 | `r9_next139/enumerate.py`, `r9_next139/subcheck.py`, `r9_next139/verify_small.py`, `r10_audit.py`, `r11_audit.py` | Of 14 subcritical and 39,113 dense cores, all 14 subcritical and 32,841 dense cores close in round 9. The remaining counts are 6,272, then 1,472, then 0. |

The enumeration for 139 starts at *y* > 10⁷. Its earlier coverage is essential. `r6global61_verify.py` and `r6wide61_verify.py` cover maxima through one million. `r8_odd/verify.py` and `r9_odd/verify.py` extend this through four million and ten million, respectively. These searches use the previously proved prefix through 127. Their complete native replays take the flag `--rerun`.

## Auditing the archived computations

The following sequence reconstructs selected early cases, checks the arithmetic of stored certificates, and checks the membership and interval joins of later batches. Some checks compare stored per-core or per-bin counts. A successful run of these commands alone does not independently regenerate all the underlying native enumeration logs.

```sh
set -e
node level61_mandatory.js
node level61_107.js
node level61_109.js
node level61_113.js
python3 level61_stage_window.py
python3 r4_127_dense_witnesses.py
python3 r4_127_ec.py
python3 r4_127_finite_audit.py
python3 r5_round_check.py
python3 r6_round_check.py
python3 r7_archive/verify_r7.py
python3 r8_union.py
python3 r9_audit.py
python3 r9_next139/enumerate.py
python3 r9_next139/subcheck.py
python3 r9_next139/verify_small.py
python3 r10_audit.py
python3 r11_low/run.py
python3 r11_coef/verify.py
python3 r11_crt/verify.py
python3 r11_high/verify.py
python3 r11_audit.py
```

For the last 1,472 cores the low-tail check covers every integer 10¹³ < *y* ≤ 10¹⁴, adjoining the earlier range through 10¹³. The initial residue-class wheel retains 2,849,883,575,044 core–integer pairs. Six additional prime moduli leave 711,971,635 pairs. Applying the remaining support-prime conditions leaves zero. The counts include integer tails before any primality test. Above 10¹⁴, the 328 negative-factor witnesses and 202 CRT/lattice certificates cover 514 distinct core IDs, with 16 in common. The partition search covers bins [6966, 7590) on all 1,472 IDs and [7590, 8188) on the remaining 958. The second phase moves two common primes to the left subset table. The resulting bin index can only increase, which preserves coverage at 7590. The two stages record 218,006,953 and 522,085,263 window matches, respectively. Neither has a survivor modulo 2³¹ − 1. The resulting conclusion is that 139 must occur in a 61-prime support. The files whose names include `149` describe a separate, unfinished omission case.

## Repeating production searches and controls

The last unbounded core in the 113 case needs both native runs. The first command pair screens the tail through 10¹³. The second pair exhausts the remaining 4,057 bins and should report 12,975,139 window matches, 397 oriented candidates after the first modulus, and zero after the second. The optional `./stage_a --audit` runs an independent sampled comparison. `./stage_a --audit-all` expands that comparison to the full bin range.

```sh
c++ -O3 -std=c++17 level61_exception.cpp -o exception
./exception 10000000000000
c++ -O3 -std=c++17 -pthread level61_stage_a.cpp -o stage_a
./stage_a
```

To regenerate the largest searches for selected later stages, the archive provides the following commands. For the other branches and the individual 137 certificates, the numbered reports and the corresponding local `README.md` files specify separate producers, controls, and ranges. No single command below reproduces the entire 61-prime proof.

```sh
# In a fresh, disposable extracted copy only. Preserve the supplied logs.
# The two sharded runners otherwise reuse every existing result.
mv r9_all137/chunks r9_all137/chunks.original
mkdir r9_all137/chunks
mv r11_high/chunks r11_high/chunks.original
mkdir r11_high/chunks

python3 r5_round_check.py --rerun
python3 r6_round_check.py --rerun
python3 r8_odd/verify.py --rerun
python3 r9_odd/verify.py --rerun
python3 r9_all137/all.py --run --workers 3
python3 r10_low/run.py r10_low/to12.json --run
python3 r10_low/run.py r10_low/to13.json --run
python3 r11_low/run.py --run --threads 2
python3 r11_high/verify.py --run --workers 2
```

`r10_audit.py --full` and `r11_audit.py --full` invoke wider suites of witness checks, saved-log comparisons, selected re-enumerations and controls. Their `--full` switches do not request every production run. For the final two ranges, `r11_low/control.py` uses planted positive instances and interval splits. `r11_high/control.py --packed --left 36` and `r11_high/control.py --packed --left 38` test the two packed table formats. A positive control helps detect a sieve that incorrectly discards every candidate. Its planted input is outside the tally of surviving solutions. The archive's modular and enumeration programs are conventional executable verifiers. No Lean certificate for the 61-prime statement accompanies them.
