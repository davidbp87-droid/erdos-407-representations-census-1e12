# Erdős #407 — representations n=2^a+3^b+2^c3^d: ordered census to 10^12

> **Correction / citation update (2026-12-26).** Wording correction (submission upenrg): ordered counts exceed the distinct-solution bound mainly because the same three numbers can fill the slots in several ways (e.g. 3^25+16+1), not only because of equalities such as 2^0=3^0. The sentence below attributing the excess only to equal term values such as 1=2^0=3^0 is corrected accordingly. This correction supersedes any contrary novelty, priority, sharpness or wording claim anywhere below in this package. Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes. AI disclosure: prepared with Muse Spark 1.3; David Balsa did not personally check this work. No peer review. Finite partial result only — not a complete solution and not prize-eligible.


Finite partial result only. Erdős #407 (Newman's question: is w(n), the number of solutions of n=2^a+3^b+2^c3^d in nonnegative exponents, bounded?) was proved by Evertse–Győry–Stewart–Tijdeman; Bajpai–Bennett (2024) proved at most 4 distinct solutions for n>=131082 and at most 9 distinct for all n. This package is not a solution
of the original problem and claims no prize.

## Result

Ordered quadruples (a,b,c,d) counted exactly for all n<=10^12 (`table.csv` lists every n with w(n)>=2). There are 549620 quadruples giving 482970 distinct n. Distribution of w: 1:427657, 2:47486, 3:5140, 4:2251, 5:242, 6:93, 7:46, 8:31, 9:15, 10:6, 11:2, 12:1. Maximum w=12 at n=37 only. Largest n<=10^12 with w>=5 is 847288609460; with w>=6 is 262403; w>=10 largest is 299 (`results.json`). Ordered counts exceed the distinct-solution bound mainly because the same three numbers can fill the slots in several ways (e.g. 3^25+16+1), not only because of equalities such as 2^0=3^0; this does not contradict Bajpai–Bennett.

## Method

`solver.c` enumerates all triples (2^a,3^b,2^c3^d) with sum<=10^12, sorts the 549620 sums and counts runs. Computation run under `nice -n 10`.

## Verification (adversarial)

`verify.py` independently enumerates quadruples in Python for all n<=2000 and for spot values 37, 83, 161, 299, 262403, 847288609460; tamper control rejected. See `ADVERSARIAL.md`. Clean-copy `./run.sh` regenerates
the table, summary and verifier output.

## Novelty check (2026-12-25, dated search, not priority proof)

No December-2026 Zenodo/DataCite record or Erdős Problem a Day submission for #407 located in dated search. Strict "untouched" does not hold (solved problem with effective bounds in the literature); only the ordered census to 10^12 is claimed.
