# qiyuan-project

**Automation Office Project** - Python toolkit for office automation

---

## Features

- File Automation - organize files, batch rename
- Office Tools - Excel/Word read/write
- Web Automation - data scraping, file download
- Data Processing - CSV/JSON ETL, report generation

## Quick Start

```bash
git clone https://github.com/tgc1101/qiyuan-project.git
cd qiyuan-project
python -m venv venv
venv\\Scripts\\activate  # Windows
pip install -r requirements.txt
```

## Usage

```python
from qiyuan.file_automation import organize_by_extension
from qiyuan.office_tools import read_excel
from qiyuan.web_automation import fetch_page
from qiyuan.data_processing import read_csv, write_csv

# Organize files by extension
stats = organize_by_extension("C:/Downloads")

# Read Excel
data = read_excel("report.xlsx")

# Web scraping
html = fetch_page("https://example.com")

# CSV processing
records = read_csv("data.csv")
write_csv(records, "output.csv")
```

## Project Structure

```
qiyuan-project/
├── .github/workflows/    # GitHub Actions
├── src/qiyuan/          # Source code
│   ├── file_automation.py
│   ├── office_tools.py
│   ├── web_automation.py
│   └── data_processing.py
├── tests/              # Unit tests
├── configs/            # Configuration
├── docs/
├── scripts/
├── README.md
├── LICENSE
├── pyproject.toml
└── requirements.txt
```

## License

MIT License (c) 2026 tgc1101
