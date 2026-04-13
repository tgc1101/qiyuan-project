"""Tests for file_automation module""".
import tempfile
from pathlib import Path
from qiyuan.file_automation import list_files


def test_list_files():
    """Test file listing with pattern."""
    with tempfile.TemporaryDirectory() as tmpdir:
        Path(tmpdir, "a.txt").touch()
        Path(tmpdir, "b.py").touch()
        files = list_files(tmpdir, "*.txt")
        assert len(files) == 1
        assert files[0].endswith(".txt")
