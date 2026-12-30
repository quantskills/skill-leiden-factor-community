from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys

import pandas as pd
import numpy as np
import pytest


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "run_leiden.py"


def prepare(tmp_path: Path) -> Path:
    curves = tmp_path / "curves.csv"
    subprocess.run(
        [sys.executable, str(ROOT / "examples/generate_smoke_curves.py"), "--output-file", str(curves)],
        check=True,
        text=True,
        capture_output=True,
    )
    return curves


def run_cli(tmp_path: Path, output_name: str) -> Path:
    curves = prepare(tmp_path)
    output = tmp_path / output_name
    command = [
        sys.executable,
        str(SCRIPT),
        "--curves",
        str(curves),
        "--output-dir",
        str(output),
        "--train-start",
        "2022-12-20",
        "--train-end",
        "2023-01-12",
        "--random-state",
        "7",
    ]
    result = subprocess.run(command, text=True, capture_output=True)
    assert result.returncode == 0, result.stderr
    return output


def test_smoke_is_deterministic_and_emits_ranked_envelope(tmp_path: Path) -> None:
    first = run_cli(tmp_path / "first", "out")
    second = run_cli(tmp_path / "second", "out")
    first_output = first / "."
    second_output = second / "."
    envelope_a = json.loads((first_output / "ranked_factor_set.json").read_text(encoding="utf-8"))
    envelope_b = json.loads((second_output / "ranked_factor_set.json").read_text(encoding="utf-8"))
    assert envelope_a["$contract"]["profile"] == "ranked-factor-set"
    stable_a = [
        {key: value for key, value in record.items() if key != "lineage"}
        for record in envelope_a["payload"]["records"]
    ]
    stable_b = [
        {key: value for key, value in record.items() if key != "lineage"}
        for record in envelope_b["payload"]["records"]
    ]
    assert stable_a == stable_b
    assignments_a = pd.read_csv(first_output / "cluster_assignments.csv")
    assignments_b = pd.read_csv(second_output / "cluster_assignments.csv")
    pd.testing.assert_frame_equal(assignments_a, assignments_b)
    assert assignments_a["representative"].sum() >= 1


@pytest.mark.parametrize("threshold,expected", [
    (0.5, [{0, 1, 2}, {3, 4, 5}, {6}]),
    (1.0, [{i} for i in range(7)]),
])
def test_graph_communities(monkeypatch, threshold, expected):
    from types import SimpleNamespace
    monkeypatch.syspath_prepend(str(ROOT / "scripts"))
    import graph_methods
    from curve_runtime import assignments

    distance = np.ones((7, 7))
    for group in ([0, 1, 2], [3, 4, 5]):
        distance[np.ix_(group, group)] = 0.1
    np.fill_diagonal(distance, 0.0)
    monkeypatch.setattr(graph_methods, "correlation_distance", lambda _: distance)
    names = list(map(str, range(7)))
    args = SimpleNamespace(resolution=1.0, similarity_threshold=threshold, random_state=7)
    result = graph_methods.fit_graph("leiden", SimpleNamespace(names=names), None, args)
    groups = [set(np.flatnonzero(result.labels == c)) for c in np.unique(result.labels)]
    assert {frozenset(g) for g in groups} == {frozenset(g) for g in expected}
    degree = result.fields["graph_degree"]
    assert result.parameters["edge_count"] == degree.sum() // 2
    assert result.parameters["isolate_count"] == (degree == 0).sum()
    assert result.parameters["community_count"] == len(expected)
    _, winners, _ = assignments(names, np.ones(7), result, None)
    assert len({w["cluster"] for w in winners}) == len(expected)
