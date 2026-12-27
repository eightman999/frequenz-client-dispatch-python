# License: MIT

"""Location of the interactive dispatch CLI's persistent history."""

import os
from pathlib import Path


def history_path() -> Path:
    """Create the CLI state directory and return the history file path."""
    state_home = Path(os.environ.get("XDG_STATE_HOME", ""))
    if not state_home.is_absolute():
        state_home = Path.home() / ".local" / "state"

    directory = state_home / "frequenz" / "dispatch" / "cli"
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    return directory / "history"
