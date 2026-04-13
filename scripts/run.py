#!/usr/bin/env python3
"""qiyuan-project quick run script"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from qiyuan.main import main
if __name__ == "__main__":
    main()
