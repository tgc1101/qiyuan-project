"""Tests for data_processing module""".
import os
import tempfile
from qiyuan.data_processing import read_csv, write_csv, read_json, write_json


def test_csv():
    """Test CSV read/write."""
    with tempfile.TemporaryDirectory() as tmpdir:
        p = os.path.join(tmpdir, "test.csv")
        data = [{"name": "Alice", "age": "25"}]
        write_csv(data, p)
        result = read_csv(p)
        assert len(result) == 1
        assert result[0]["name"] == "Alice"


def test_json():
    """Test JSON read/write."""
    with tempfile.TemporaryDirectory() as tmpdir:
        p = os.path.join(tmpdir, "test.json")
        data = {"name": "test", "value": 123}
        write_json(data, p)
        result = read_json(p)
        assert result["name"] == "test"
