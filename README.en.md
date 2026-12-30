# Leiden Factor Community Detection

[Simplified Chinese](README.md) | English

`skill-leiden-factor-community` is an independent QuantSkills Community Project. Partition factors with train-only Leiden community detection on a declared similarity graph.

## Method and artifacts

Train IC and spread curves determine the positive edge weights. Thresholding chooses the graph edges; resolution controls the RBConfiguration partition on that graph. Isolates become singleton communities. Inspect degree and membership in `cluster_assignments.csv` and reconcile the edge, isolate and community counts in `method_metadata.json`.

## Scope

- Use when an agent needs modularity-based communities in a sparse factor-similarity graph.
- Do not silently alter graph sparsification or resolution after inspecting downstream results.
- Valid and OOS or holdout data must follow the freeze and leakage rules in `SKILL.md`.

## Research disclosure

- Data source: use only public data, user-provided local data, or material the user has the right to use, and record provenance.
- Assumptions: state time semantics, universe construction, factor direction, missing-value handling, and label availability.
- Parameters: persist thresholds, seeds, split boundaries, preprocessing, and method settings.
- Limitations: disclose sample dependence, instability, approximations, missingness, and untested regimes.
- Risk boundary: all artifacts are for quantitative research and education only.

## Current status

- Catalog: `02.factor-selection`
- Workflow: `factor-screening`
- Validation: `runnable`
- License: `GPL-3.0-only`

The repository contains an execution-tested Python CLI, independent dependencies, a synthetic fixture generator, and pytest smoke tests.

## Runnable implementation

```bash
python -m pip install -r requirements.txt
python scripts/run_leiden.py \
  --curves /path/to/train_curves.csv \
  --similarity-threshold 0.5 \
  --resolution 1.0 \
  --output-dir /path/to/output \
  --train-start 2020-01-01 \
  --train-end 2023-12-31
python -m pytest -q
```

The primary structured output is `ranked_factor_set.json` using the `ranked-factor-set` 1.0.0 profile. Additional artifacts provide method-specific audit evidence.

## Entrypoints

- `SKILL.md`: canonical Skill instructions and QuantSkills frontmatter.
- `references/protocol.md`: temporal boundary, input audit, and output acceptance contract.
- `references/source_boundary.md`: data, licensing, privacy, and research-risk boundary.

## Disclaimer

This project is for quantitative research and education only. It is not investment advice, a return guarantee, or production approval.
