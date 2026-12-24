"""What people install is what is in this repository."""
import importlib.metadata
import subprocess
import sys

import conservation_enforcer


def test_version_matches_the_installed_package():
    assert conservation_enforcer.__version__ == importlib.metadata.version("conservation-enforcer")


def test_bot_imports_without_pygithub():
    code = ("import sys; sys.modules['github'] = None; "
            "import github_bot.conservation_github_bot as b; assert not b.GITHUB_AVAILABLE")
    proc = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert proc.returncode == 0, proc.stderr
