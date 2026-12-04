"""The offline checks run before the release job can request an OIDC token."""
from pathlib import Path
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.skipif(
    not (ROOT / "scripts/check_release.py").is_file(),
    reason="release tooling lives in the repository",
)
def test_tag_and_release_file_set(tmp_path):
    version = (ROOT / "VERSION").read_text().strip()
    tag = f"v{version}"

    def check(*args):
        return subprocess.run(
            [sys.executable, ROOT / "scripts/check_release.py", *args],
            capture_output=True, text=True,
        )

    assert check(tag).returncode == 0
    assert check(tag + "-mismatch").returncode != 0
    for package in ("graphsight_pro", "graphsight_pro_langgraph"):
        for suffix in (".tar.gz", "-py3-none-any.whl"):
            (tmp_path / f"{package}-{version}{suffix}").touch()
    assert check(tag, "--dist", tmp_path).returncode == 0
    (tmp_path / "unexpected.whl").touch()
    assert check(tag, "--dist", tmp_path).returncode != 0
