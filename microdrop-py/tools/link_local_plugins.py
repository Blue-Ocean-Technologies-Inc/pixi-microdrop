# (C) Copyright 2024-2026 Blue Ocean Technologies, Inc., Toronto, ON
# All rights reserved.
#
# This software is provided without warranty under the terms of the AGPL-3.0
# license included in LICENSE and may be redistributed only under the
# conditions described in the aforementioned license. The license is also
# available online at https://www.gnu.org/licenses/agpl-3.0.txt
#
# Thanks for using Microdrop open source!
"""Editable-install the plugin clones present on this machine.

Run through ``pixi run -e test link-local-plugins`` (or ``microdrop-local``,
which runs it first). The clones stay out of the pixi manifest because a path
dependency has to exist on every machine that locks, CI included. An editable
install also registers the plugin entry points that Manage Plugins discovers.
"""

# Standard library imports.
import os
import subprocess
import sys
from pathlib import Path

WORKSPACE = Path(__file__).resolve().parents[1]
PLUGIN_CLONES = ["fluorescence", "heater", "magnet", "gamepad"]

#: `default` carries the released magnet package, which a clone would overwrite.
TARGET_ENVIRONMENT = "test"


def main():
    """Install each clone that exists, without touching its dependencies."""
    environment = os.environ.get("PIXI_ENVIRONMENT_NAME")

    if environment != TARGET_ENVIRONMENT:
        sys.exit(
            f"link-local-plugins targets the `{TARGET_ENVIRONMENT}` environment, "
            f"not `{environment}`: run it with `pixi run -e {TARGET_ENVIRONMENT}`."
        )

    for name in PLUGIN_CLONES:
        clone = WORKSPACE / f"{name}-microdrop-plugin-py"

        if not (clone / "pyproject.toml").is_file():
            print(f"skip {clone.name}: not on this machine")
            continue

        subprocess.run(
            [
                sys.executable,
                "-m",
                "pip",
                "install",
                "-q",
                "--no-deps",
                "-e",
                str(clone),
            ],
            check=True,
        )


if __name__ == "__main__":
    main()
