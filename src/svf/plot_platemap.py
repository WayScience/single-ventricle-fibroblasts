"""Draw the pilot plate layout from platemap.csv.

Left: the cell type in each well.
Right: the seeding density in each well.
Wells with no cells (empty columns and blank wells) are grey.
All six pilot plates share this one layout.

Command line (from the repository root):
    uv run poe plot-platemap [platemap.csv] [output.png]
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.axes import Axes
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch

ROWS, COLS = 16, 24


def grid(platemap: pd.DataFrame, column: str, order: list) -> list[list[float]]:
    """Return a 16 x 24 grid of category indices (NaN where the well is unused)."""
    out = [[float("nan")] * COLS for _ in range(ROWS)]
    index = {value: i for i, value in enumerate(order)}
    for row, col, value in zip(
        platemap["row"], platemap["col"], platemap[column], strict=True
    ):
        out[row - 1][col - 1] = index[value]
    return out


def draw(ax: Axes, data: list[list[float]], cmap: ListedColormap, title: str) -> None:
    ax.imshow(data, cmap=cmap, vmin=0, vmax=cmap.N - 1, aspect="equal")
    ax.set_xticks(range(COLS), [str(c) for c in range(1, COLS + 1)], fontsize=7)
    ax.set_yticks(range(ROWS), [chr(65 + r) for r in range(ROWS)], fontsize=7)
    ax.xaxis.tick_top()
    ax.set_xticks([x - 0.5 for x in range(COLS + 1)], minor=True)
    ax.set_yticks([y - 0.5 for y in range(ROWS + 1)], minor=True)
    ax.grid(which="minor", color="white", linewidth=1)
    ax.tick_params(which="both", length=0)
    ax.set_facecolor("#dddddd")
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_title(title, pad=22, fontsize=10)


def plot_platemap(
    csv: str | Path = "metadata/pilot/platemap.csv",
    out: str | Path = "metadata/pilot/platemap.png",
    title: str = "Pilot plate layout (384-well; identical on all 6 plates)",
) -> None:
    """Draw the plate layout (cell type and seeding density) from a platemap.

    Args:
        csv (str | Path):
            Platemap CSV with well, row, col, cell_type and cells_per_well.
        out (str | Path):
            Output image. Defaults to "metadata/pilot/platemap.png".
        title (str):
            Figure title.
    """
    csv, out = Path(csv), Path(out)
    platemap = pd.read_csv(csv)
    types = sorted(platemap["cell_type"].unique())
    densities = sorted(platemap["cells_per_well"].unique())
    type_cmap = ListedColormap(plt.get_cmap("tab20")(range(len(types))))
    density_cmap = ListedColormap(
        plt.get_cmap("viridis")(
            [i / max(len(densities) - 1, 1) for i in range(len(densities))]
        )
    )

    fig, (left, right) = plt.subplots(1, 2, figsize=(15, 6.2))
    try:
        draw(left, grid(platemap, "cell_type", types), type_cmap, "Cell type")
        draw(
            right,
            grid(platemap, "cells_per_well", densities),
            density_cmap,
            "Seeding density (cells per well)",
        )
        left.legend(
            handles=[Patch(color=type_cmap(i), label=t) for i, t in enumerate(types)],
            loc="upper center",
            bbox_to_anchor=(0.5, -0.02),
            ncol=6,
            fontsize=7,
            frameon=False,
        )
        right.legend(
            handles=[
                Patch(color=density_cmap(i), label=f"{d:,}")
                for i, d in enumerate(densities)
            ]
            + [Patch(color="#dddddd", label="no cells")],
            loc="upper center",
            bbox_to_anchor=(0.5, -0.02),
            ncol=5,
            fontsize=8,
            frameon=False,
        )
        fig.suptitle(title, fontsize=12, y=0.99)
        out.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(out, dpi=200, bbox_inches="tight")
    finally:
        plt.close(fig)
    print(f"wrote {out}")
