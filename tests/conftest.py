"""
conftest.py for pytest configuration.
"""

import json
from pathlib import Path

import pytest

LAYOUT_XML = """<?xml version="1.0" encoding="utf-8"?>
<AssayLayout>
  <Layer>
    <Name>Compound</Name>
    <Well><Row>1</Row><Col>1</Col><Value /></Well>
  </Layer>
  <Layer>
    <Name>Cell Type</Name>
    {types}
  </Layer>
  <Layer>
    <Name>Cell Count</Name>
    {counts}
  </Layer>
</AssayLayout>
"""

# (row, col, cell type, cells per well) for a few wells of the 16 x 24 plate
WELLS = [
    (1, 1, "type A", "750"),
    (1, 2, "type B", "750"),
    (2, 2, "type B", "1500"),
    (16, 24, "type A", "1500"),
]


def _layer(wells: list[tuple[int, int, str, str]], index: int) -> str:
    return "".join(
        f"<Well><Row>{w[0]}</Row><Col>{w[1]}</Col><Value>{w[index]}</Value></Well>"
        for w in wells
    )


def make_plate(
    hs: Path, folder: str, name: str, wells: list[tuple[int, int, str, str]]
) -> None:
    """
    Write a minimal plate measurement folder (assay layout and keyword file).
    """
    (hs / folder / "assaylayout").mkdir(parents=True)
    (hs / folder / "assaylayout" / "layout.xml").write_text(
        LAYOUT_XML.format(types=_layer(wells, 2), counts=_layer(wells, 3))
    )
    (hs / folder / f"{folder}.kw.txt").write_text(
        "Version\t1.0.3\n" + json.dumps({"PLATENAME": name}, indent=2)
    )


@pytest.fixture
def hs_folder(tmp_path: Path) -> Path:
    """
    A folder with two plates that share one layout.
    """
    hs = tmp_path / "hs"
    make_plate(hs, "folder-1", "plate 24h P1", WELLS)
    make_plate(hs, "folder-2", "plate 24h P2", WELLS)
    return hs
