"""
Tests for the cli module.
"""

import subprocess
from pathlib import Path


def test_build_and_plot_platemap_cli(hs_folder: Path, tmp_path: Path) -> None:
    """
    Test the platemap commands from the CLI.
    """

    subprocess.run(
        [
            "uv",
            "run",
            "single-ventricle-fibroblasts",
            "build_platemap",
            str(hs_folder),
            f"--out={tmp_path}",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    assert (tmp_path / "platemap.csv").exists()

    subprocess.run(
        [
            "uv",
            "run",
            "single-ventricle-fibroblasts",
            "plot_platemap",
            f"--csv={tmp_path / 'platemap.csv'}",
            f"--out={tmp_path / 'platemap.png'}",
        ],
        capture_output=True,
        text=True,
        check=True,
    )
    assert (tmp_path / "platemap.png").exists()
