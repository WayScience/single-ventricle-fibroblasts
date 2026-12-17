"""Build platemap.csv and barcode_platemap.csv from the imager's assay layouts.

Each plate's measurement folder holds an assay layout (assaylayout/*.xml) with
per-well "Cell Type" and "Cell Count" layers, and a keyword file (*.kw.txt)
with the plate name.
The "Cell Type" value (for example "P0001 RV") is split into a sample ID and a
ventricle (RV or LV).
All plates are checked to have the same layout, which is written once.
The platemap also has a combined "condition" column (sample ID, ventricle and
seeding density joined by underscores, for example "P0001_RV_4000").
The separate columns are the ones to analyze.
"condition" is kept because CytoDxRx reads one combined key per well.
The barcode table also records each plate's time point (hours) and replicate,
read from the plate name.

Command line (from the repository root):
    uv run poe build-platemap <hs folder on the shared project folder> [out dir]
"""

import json
import re
from pathlib import Path

import pandas as pd

ROWS, COLS = 16, 24  # 384-well plate


def read_layout(folder: Path) -> dict[tuple[int, int], dict[str, str]]:
    """Return {(row, col): {layer name: value}} from a plate's assay layout."""
    xml = next((folder / "assaylayout").glob("*.xml")).read_text(
        encoding="utf-8", errors="replace"
    )
    layout: dict[tuple[int, int], dict[str, str]] = {}
    for layer in re.finditer(r"<Layer>(.*?)</Layer>", xml, re.S):
        body = layer.group(1)
        name_match = re.search(r"<Name>(.*?)</Name>", body)
        if name_match is None:
            continue
        name = name_match.group(1)
        for well in re.finditer(
            r"<Well>\s*<Row>(\d+)</Row>\s*<Col>(\d+)</Col>\s*<Value>(.*?)</Value>",
            body,
        ):
            key = (int(well.group(1)), int(well.group(2)))
            layout.setdefault(key, {})[name] = well.group(3)
    return layout


def plate_name(folder: Path) -> str:
    """Return the plate name from the measurement's keyword file."""
    text = next(folder.glob("*.kw.txt")).read_text()
    return json.loads(text[text.index("{") : text.rindex("}") + 1])["PLATENAME"]


def split_cell_type(value: str) -> tuple[str, str]:
    """Split a "Cell Type" value such as "P0001 RV" into (sample ID, ventricle).

    The ventricle is empty when the value does not end in RV or LV.
    """
    match = re.fullmatch(r"(.+?)\s+(RV|LV)", value.strip())
    return (match.group(1), match.group(2)) if match else (value.strip(), "")


def plate_time_point_and_replicate(name: str) -> tuple[int | None, int | None]:
    """Return (hours, replicate number) from a plate name such as "... 24h P2".

    Either value is None when the name does not contain it.
    """
    hours = re.search(r"\b(\d+)\s*h\b", name)
    replicate = re.search(r"\bP(\d+)\b", name)
    return (
        int(hours.group(1)) if hours else None,
        int(replicate.group(1)) if replicate else None,
    )


def position_class(row: int, col: int) -> str:
    """Return corner, edge or inner for a well of the 16 x 24 plate."""
    on_row_edge, on_col_edge = row in (1, ROWS), col in (1, COLS)
    if on_row_edge and on_col_edge:
        return "corner"
    return "edge" if on_row_edge or on_col_edge else "inner"


def build_platemap(hs: str | Path, out: str | Path = "metadata/pilot") -> None:
    """Write platemap.csv and barcode_platemap.csv for the plates under ``hs``.

    Args:
        hs (str | Path):
            Folder holding the plate measurement folders.
        out (str | Path):
            Output folder. Defaults to "metadata/pilot".

    Raises:
        SystemExit:
            If two plates share a name or the plates do not all share one layout.
    """
    hs, out = Path(hs), Path(out)
    folders = sorted(p for p in hs.iterdir() if (p / "assaylayout").is_dir())
    layouts: dict[str, dict] = {}
    for folder in folders:
        name = plate_name(folder)
        if name in layouts:
            raise SystemExit(f"duplicate plate name {name!r} in {folder.name!r}")
        layouts[name] = read_layout(folder)
    first_name, first = next(iter(layouts.items()))
    for name, layout in layouts.items():
        if layout != first:
            raise SystemExit(f"layout of {name!r} differs from {first_name!r}")

    wells = []
    for (row, col), layers in sorted(first.items()):
        sample_id, ventricle = split_cell_type(layers["Cell Type"])
        cells = int(layers["Cell Count"])
        wells.append(
            {
                "well": f"{chr(64 + row)}{col:02d}",
                "row": row,
                "col": col,
                "sample_id": sample_id,
                "ventricle": ventricle,
                "cells_per_well": cells,
                # CytoDxRx needs one combined key per well; no spaces or "|".
                "condition": "_".join(filter(None, [sample_id, ventricle, str(cells)])),
                "position_class": position_class(row, col),
            }
        )
    out.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(wells).to_csv(out / "platemap.csv", index=False, lineterminator="\n")
    barcodes = []
    for name in sorted(layouts):
        hours, replicate = plate_time_point_and_replicate(name)
        barcodes.append(
            {
                "plate_barcode": name,
                "platemap_file": "platemap",
                "time_point": hours,
                "replicate": replicate,
            }
        )
    pd.DataFrame(barcodes).astype({"time_point": "Int64", "replicate": "Int64"}).to_csv(
        out / "barcode_platemap.csv", index=False, lineterminator="\n"
    )
    print(f"{len(layouts)} plates, one shared layout, {len(wells)} wells -> {out}")
