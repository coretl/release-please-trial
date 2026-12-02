import subprocess
import sys

from rp_trial import __version__


def test_cli_version():
    cmd = [sys.executable, "-m", "rp_trial", "--version"]
    assert subprocess.check_output(cmd).decode().strip() == __version__
