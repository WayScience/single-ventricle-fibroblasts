"""
CLI for svf
"""

import fire

from svf.build_platemap import build_platemap
from svf.plot_platemap import plot_platemap


class SvfCLI:
    def build_platemap(
        self,
        hs: str,
        out: str = "metadata/pilot",
    ) -> None:
        """
        CLI interface for build_platemap.

        Args:
            hs (str):
                Folder holding the plate measurement folders.
            out (str):
                Output folder.
                Defaults to 'metadata/pilot'.
        """
        build_platemap(hs=hs, out=out)

    def plot_platemap(
        self,
        csv: str = "metadata/pilot/platemap.csv",
        out: str = "metadata/pilot/platemap.png",
        columns: str = "sample_id,ventricle,cells_per_well",
    ) -> None:
        """
        CLI interface for plot_platemap.

        Args:
            csv (str):
                Platemap CSV.
                Defaults to 'metadata/pilot/platemap.csv'.
            out (str):
                Output image.
                Defaults to 'metadata/pilot/platemap.png'.
            columns (str):
                Comma-separated platemap columns to draw, one panel each.
                Defaults to 'sample_id,ventricle,cells_per_well'.
        """
        plot_platemap(csv=csv, out=out, columns=columns.split(","))


def trigger() -> None:
    """
    Trigger the CLI to run.
    """
    fire.Fire(SvfCLI)
