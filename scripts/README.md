# Scripts

Install dependencies with `python -m pip install -r requirements.txt`. Run `run_leiden.py` from the repository root:

```bash
python scripts/run_leiden.py \
  --curves /path/to/train_curves.csv \
  --similarity-threshold 0.5 \
  --resolution 1.0 \
  --output-dir /path/to/output \
  --train-start 2020-01-01 \
  --train-end 2023-12-31
```

The command writes a registered ranked factor set together with cluster assignments, method metadata, method-specific arrays and audit receipts. The Train graph is saved as an NPY file; assignments include node degrees. Outputs belong outside the repository or under an ignored output directory.
