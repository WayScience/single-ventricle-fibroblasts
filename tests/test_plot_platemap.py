"""
Tests for the plot_platemap module.
"""

import math
from pathlib import Path

import pandas as pd

from svf.build_platemap import build_platemap
from svf.plot_platemap import COLS, ROWS, categories, grid, plot_platemap


def test_grid(hs_folder: Path, tmp_path: Path) -> None:
    """
    The grid holds one index per used well and NaN elsewhere.
    """
    build_platemap(hs=hs_folder, out=tmp_path)
    platemap = pd.read_csv(tmp_path / "platemap.csv")
    types = categories(platemap, "sample_id")

    result = grid(platemap, "sample_id", types)

    assert len(result) == ROWS
    assert len(result[0]) == COLS
    assert result[0][0] == types.index("S1")
    assert result[0][1] == types.index("S2")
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


def test_plot_platemap_columns(hs_folder: Path, tmp_path: Path) -> None:
    """
    Any platemap columns can be drawn, one panel each.
    """
    build_platemap(hs=hs_folder, out=tmp_path)
    out = tmp_path / "platemap.png"

    plot_platemap(csv=tmp_path / "platemap.csv", out=out, columns=["ventricle"])

    assert out.read_bytes().startswith(b"\x89PNG")
