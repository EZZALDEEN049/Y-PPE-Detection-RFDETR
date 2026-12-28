# SRAC-PPE Stage 03 registration

**Record SRAC-PPE-S03-1.0, 28 December 2026.** This is a prospective repository record for a single-site study. The first commit adding this directory timestamps the methods. The full Git commit is the registration identifier. There is no independent registry number, completed field evaluation, site authorization or safety certification in this record.

## Files

- [Research protocol and statistical analysis plan](PROTOCOL.md) contains the population, sampling, hypotheses, thresholds, comparative tests, sensitivity analyses, stopping and change rules.
- [Design configuration](design.json) fixes numerical choices. [Data dictionary and split contract](DATA_DICTIONARY.md) describes controlled records. [Change history](CHANGELOG.md) preserves the differences from CP-02.
- [Statistical functions](risk_plan.py) and [sampling and selection](selection.py) implement reference calculations. [Planning output](planning.json) contains theoretical values. Pairs of minima are ordered FC then UC.
- [Tests](test_plan.py), [pinned environment](requirements.txt) and [file digests](SHA256SUMS) support verification. Leave this version intact. Make amendments in new versioned directories.

## Reproduction

From this directory, use Python 3.12 with the pinned NumPy and SciPy versions in an isolated environment. The following commands do not access site images or services.

```sh
sha256sum -c SHA256SUMS
python3 -m unittest -v
python3 risk_plan.py
python3 selection.py
```

Local check on 28 December 2026 with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0 passed 23 synthetic and mathematical tests. All 24 table minima matched the earlier [binomial calculator](../../tools/risk_budget.py) at grid sizes nine and one. Direct binomial tails agreed with all 1,404 beta-quantile decisions across both endpoint limits and every count from zero through 400 or 300 in their respective splits. The nested-error planning probabilities were also checked by direct multinomial summation.

## Reading the outcome

Calibration requires 400 independent positive index workers. For each of nine candidates, both error counts must be within 8 FC and 40 UC, with the operational checks satisfied. The one locked test uses a separate 300 positives and permits at most 7 FC and 32 UC. FC is contained within UC. The threshold and workload decisions are fixed before test access. These are conditional study criteria, never observed results.

The case quota is demanding. Even if 10% of independent components yield a qualifying index worker, the 90% joint quota scenario requires 8,095 eligible components including score fitting. This calculation cannot turn adjacent video frames into independent observations.

## Implementation boundaries

The statistical routines operate on pre-audited inputs. They do not identify workers, run RF-DETR, fit the score, authenticate mandates, decide permissions, prove group independence or enforce access controls. The caller must verify data provenance, split membership, ordering and the locked policy. The historical software archive remains unchanged. Test-source matching, operational integration, baseline execution and real evaluation are still open.

The [prior checkpoint](../../CHECKPOINT_CP-02_2026-12-28.md) remains the historical starting point. The [roadmap](../../ROADMAP_MASTER_2026-12-28.md) controls later stages.
