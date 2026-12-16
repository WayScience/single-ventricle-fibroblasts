"""
Tests for the plot_platemap module.
"""

import math
from pathlib import Path

import pandas as pd

from svf.build_platemap import build_platemap
from svf.plot_platemap import COLS, ROWS, grid, plot_platemap


def test_grid(hs_folder: Path, tmp_path: Path) -> None:
    """
    The grid holds one index per used well and NaN elsewhere.
    """
    build_platemap(hs=hs_folder, out=tmp_path)
    platemap = pd.read_csv(tmp_path / "platemap.csv")
    types = sorted(platemap["cell_type"].unique())

    result = grid(platemap, "cell_type", types)

    assert len(result) == ROWS
    assert len(result[0]) == COLS
    assert result[0][0] == types.index("type A")
    assert result[0][1] == types.index("type B")
    assert math.isnan(result[0][2])
    assert sum(not math.isnan(v) for row in result for v in row) == len(platemap)


def test_plot_platemap(hs_folder: Path, tmp_path: Path) -> None:
    """
    The figure is written as a PNG.
    """
    build_platemap(hs=hs_folder, out=tmp_path)
    out = tmp_path / "figures" / "platemap.png"

    plot_platemap(csv=tmp_path / "platemap.csv", out=out)

    assert out.read_bytes().startswith(b"\x89PNG")
