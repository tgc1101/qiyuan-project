"""Data processing module""".
import csv
import json
from typing import List, Dict, Any


def read_csv(file_path: str, encoding: str = "utf-8-sig") -> List[Dict]:
    """Read CSV file into list of dicts."""
    with open(file_path, "r", encoding=encoding, newline="") as f:
        return list(csv.DictReader(f))


def write_csv(data: List[Dict], file_path: str, encoding: str = "utf-8-sig"):
    """Write list of dicts to CSV file."""
    if not data:
        return
    with open(file_path, "w", encoding=encoding, newline="") as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)


def read_json(file_path: str, encoding: str = "utf-8") -> Any:
    """Read JSON file."""
    with open(file_path, "r", encoding=encoding) as f:
        return json.load(f)


def write_json(data: Any, file_path: str, indent: int = 2, encoding: str = "utf-8"):
    """Write data to JSON file."""
    with open(file_path, "w", encoding=encoding) as f:
        json.dump(data, f, ensure_ascii=False, indent=indent)
