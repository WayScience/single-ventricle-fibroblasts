"""
Tests for the build_platemap module.
"""

from pathlib import Path

import pandas as pd
import pytest
from conftest import WELLS, make_plate

from svf.build_platemap import build_platemap, position_class


def test_position_class() -> None:
    """
    Corners, edges and inner wells are told apart.
    """
    assert position_class(1, 1) == "corner"
    assert position_class(16, 24) == "corner"
    assert position_class(1, 5) == "edge"
    assert position_class(8, 24) == "edge"
    assert position_class(8, 12) == "inner"


def test_build_platemap(hs_folder: Path, tmp_path: Path) -> None:
    """
    One platemap is written for plates that share a layout.
    """
    out = tmp_path / "out"
    build_platemap(hs=hs_folder, out=out)

    platemap = pd.read_csv(out / "platemap.csv")
    assert list(platemap.columns) == [
        "well",
        "row",
        "col",
        "cell_type",
        "cells_per_well",
        "condition",
        "position_class",
    ]
    assert len(platemap) == len(WELLS)
    first = platemap.iloc[0]
    assert first["well"] == "A01"
    assert first["condition"] == "type A | 750"
    assert first["position_class"] == "corner"
    assert platemap.loc[platemap["well"] == "B02", "position_class"].item() == "inner"

    barcodes = pd.read_csv(out / "barcode_platemap.csv")
    assert list(barcodes["plate_barcode"]) == ["plate 24h P1", "plate 24h P2"]
    assert set(barcodes["platemap_file"]) == {"platemap"}


def test_build_platemap_layouts_differ(hs_folder: Path, tmp_path: Path) -> None:
    """
    Plates with different layouts are rejected.
    """
    make_plate(hs_folder, "folder-3", "plate 24h P3", [*WELLS[:-1], (16, 24, "x", "1")])
    with pytest.raises(SystemExit, match="differs"):
        build_platemap(hs=hs_folder, out=tmp_path / "out")


def test_build_platemap_duplicate_names(hs_folder: Path, tmp_path: Path) -> None:
    """
    Two plates with the same name are rejected, even with identical layouts.
    """
    make_plate(hs_folder, "folder-3", "plate 24h P1", WELLS)
    with pytest.raises(SystemExit, match="duplicate"):
        build_platemap(hs=hs_folder, out=tmp_path / "out")
