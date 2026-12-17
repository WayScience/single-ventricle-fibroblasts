"""Draw a plate layout from platemap.csv.

One panel per platemap column (by default sample, ventricle and seeding density).
Wells that are empty or not in the platemap are grey, and each panel's legend says so.
Pilot plates share one layout, so one figure covers all of them.

Command line (from the repository root):
    uv run poe plot-platemap [platemap.csv] [output.png]
"""

from collections.abc import Sequence
from numbers import Integral
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.axes import Axes
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch

ROWS, COLS = 16, 24
EMPTY_COLOR = "#dddddd"
DEFAULT_COLUMNS = ("sample_id", "ventricle", "cells_per_well")
TITLES = {
    "sample_id": "Sample",
    "ventricle": "Ventricle",
    "cells_per_well": "Seeding density (cells per well)",
}


def grid(platemap: pd.DataFrame, column: str, order: list) -> list[list[float]]:
    """Return a 16 x 24 grid of category indices (NaN where the well is unused)."""
    out = [[float("nan")] * COLS for _ in range(ROWS)]
    index = {value: i for i, value in enumerate(order)}
    for row, col, value in zip(
        platemap["row"], platemap["col"], platemap[column], strict=True
    ):
        if value in index:
            out[row - 1][col - 1] = index[value]
    return out


def categories(platemap: pd.DataFrame, column: str) -> list:
    """Return the sorted distinct non-empty values of a platemap column."""
    return sorted(platemap[column].dropna().unique())


def colormap(platemap: pd.DataFrame, column: str, count: int) -> ListedColormap:
    """Return a sequential map for numeric columns and a categorical map otherwise."""
    if pd.api.types.is_numeric_dtype(platemap[column]):
        return ListedColormap(
            plt.get_cmap("viridis")([i / max(count - 1, 1) for i in range(count)])
        )
    return ListedColormap(plt.get_cmap("tab20")(range(count)))


def label(value: object) -> str:
    """Return a legend label (thousands separators for numbers)."""
    return f"{value:,}" if isinstance(value, Integral) else str(value)


def draw(ax: Axes, data: list[list[float]], cmap: ListedColormap, title: str) -> None:
    """Draw one 16 x 24 panel."""
    ax.imshow(data, cmap=cmap, vmin=0, vmax=cmap.N - 1, aspect="equal")
    ax.set_xticks(range(COLS), [str(c) for c in range(1, COLS + 1)], fontsize=8)
    ax.set_yticks(range(ROWS), [chr(65 + r) for r in range(ROWS)], fontsize=8)
    ax.xaxis.tick_top()
    ax.set_xticks([x - 0.5 for x in range(COLS + 1)], minor=True)
    ax.set_yticks([y - 0.5 for y in range(ROWS + 1)], minor=True)
    ax.grid(which="minor", color="white", linewidth=1)
    ax.tick_params(which="both", length=0)
    ax.set_facecolor(EMPTY_COLOR)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_title(title, pad=12, fontsize=12)


def plot_platemap(
    csv: str | Path = "metadata/pilot/platemap.csv",
    out: str | Path = "metadata/pilot/platemap.png",
    columns: Sequence[str] = DEFAULT_COLUMNS,
    title: str = "Pilot plate layout (384-well; identical on all 6 plates)",
) -> None:
    """Draw the plate layout, one panel per platemap column.

    Args:
        csv (str | Path):
            Platemap CSV with row, col and the columns to draw.
        out (str | Path):
            Output image. Defaults to "metadata/pilot/platemap.png".
        columns (Sequence[str]):
            Platemap columns to draw, one panel each.
            Defaults to sample_id, ventricle and cells_per_well.
        title (str):
            Figure title.
    """
    csv, out = Path(csv), Path(out)
    platemap = pd.read_csv(csv)
    fig, _ = plt.subplots(1, len(columns), figsize=(9 * len(columns), 7.2))
    try:
        for ax, column in zip(fig.axes, columns, strict=True):
            order = categories(platemap, column)
            cmap = colormap(platemap, column, len(order))
            draw(
                ax,
                grid(platemap, column, order),
                cmap,
                TITLES.get(column, column.replace("_", " ").capitalize()),
            )
            ax.legend(
                handles=[
                    Patch(color=cmap(i), label=label(v)) for i, v in enumerate(order)
                ]
                + [Patch(color=EMPTY_COLOR, label="empty (no cells)")],
                loc="upper center",
                bbox_to_anchor=(0.5, -0.01),
                ncol=min(len(order) + 1, 5),
                fontsize=10,
                frameon=False,
            )
        fig.suptitle(title, fontsize=16)
        fig.tight_layout(rect=(0, 0, 1, 0.96))
        out.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out, dpi=200, bbox_inches="tight")
    finally:
        plt.close(fig)
    print(f"wrote {out}")
