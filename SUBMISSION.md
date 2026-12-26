# Submission — Erdős Problem #407 (finite exact result)

> **Correction / citation update (2026-12-26).** Wording correction (submission upenrg): ordered counts exceed the distinct-solution bound mainly because the same three numbers can fill the slots in several ways (e.g. 3^25+16+1), not only because of equalities such as 2^0=3^0. The sentence below attributing the excess only to equal term values such as 1=2^0=3^0 is corrected accordingly. This correction supersedes any contrary novelty, priority, sharpness or wording claim anywhere below in this package. Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes. AI disclosure: prepared with Muse Spark 1.3; David Balsa did not personally check this work. No peer review. Finite partial result only — not a complete solution and not prize-eligible.


- Submitter: David Balsa <davidbp87@gmail.com>
- Date: 2026-12-25
- Publish consent: yes
- Repository: https://github.com/davidbp87-droid/erdos-407-representations-census-1e12
- AI disclosure: prepared with Muse Spark 1.3. David Balsa did not
  personally check this work. It has not been peer reviewed.

## Claim

Finite partial result only — not a solution of #407 and no prize claim.

Ordered w(n) census to 10^12: 549620 quadruples, 482970 distinct n, max w=12 at n=37, largest w>=5 at n=847288609460, full distribution in results.json.

## How to check

    ./run.sh          # regenerate table + summary + verifier
    python3 verify.py # independent check + negative control

Novelty check 2026-12-25: No December-2026 Zenodo/DataCite record or Erdős Problem a Day submission for #407 located in dated search. Strict "untouched" does not hold (solved problem with effective bounds in the literature); only the ordered census to 10^12 is claimed.
