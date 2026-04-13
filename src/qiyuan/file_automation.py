"""File automation module""".
import os
import shutil
from pathlib import Path
from typing import List, Optional


def list_files(directory: str, pattern: str = "*") -> List[str]:
    """List all files matching pattern in directory."""
    path = Path(directory)
    return [str(f) for f in path.glob(pattern) if f.is_file()]


def organize_by_extension(source_dir: str, target_dir: Optional[str] = None) -> dict:
    """Organize files by extension into subdirectories."""
    target_dir = target_dir or os.path.join(source_dir, "organized")
    os.makedirs(target_dir, exist_ok=True)
    stats = {}
    for file_path in list_files(source_dir):
        ext = Path(file_path).suffix.lower() or "no_extension"
        ext_dir = os.path.join(target_dir, ext.lstrip("."))
        os.makedirs(ext_dir, exist_ok=True)
        filename = os.path.basename(file_path)
        dest_path = os.path.join(ext_dir, filename)
        counter = 1
        while os.path.exists(dest_path):
            name, extension = os.path.splitext(filename)
            dest_path = os.path.join(ext_dir, f"{name}_{counter}{extension}")
            counter += 1
        shutil.move(file_path, dest_path)
        stats[ext] = stats.get(ext, 0) + 1
    return stats
