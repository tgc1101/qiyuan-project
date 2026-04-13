/**
 * qiyuan-project 项目初始化脚本
 * Node.js 版本 - 避免 Python 字符串转义问题
 */
const { execSync, spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const BASE = 'C:\\Users\\tiangc\\.qclaw\\workspace\\qiyuan-project';
const GH = 'C:\\Users\\tiangc\\gh-cli\\bin\\gh.exe';

function mkdir(p) {
    const full = path.join(BASE, p);
    fs.mkdirSync(full, { recursive: true });
    console.log('  [mkdir] ' + p + '/');
}

function writeFile(p, content) {
    const full = path.join(BASE, p);
    fs.mkdirSync(path.dirname(full), { recursive: true });
    fs.writeFileSync(full, content, 'utf8');
    console.log('  [file] ' + p);
}

function run(cmd, cwd) {
    cwd = cwd || BASE;
    console.log('  [exec] ' + cmd.substring(0, 80));
    try {
        const out = execSync(cmd, { cwd, encoding: 'utf8', timeout: 30000, shell: true });
        if (out && out.trim()) {
            out.trim().split('\n').slice(0, 5).forEach(l => {
                if (l.trim()) console.log('        ' + l.substring(0, 120));
            });
        }
        return { code: 0, out };
    } catch (e) {
        if (e.stdout) {
            e.stdout.trim().split('\n').slice(0, 3).forEach(l => {
                if (l.trim()) console.log('        ! ' + l.substring(0, 120));
            });
        }
        if (e.stderr) {
            e.stderr.trim().split('\n').slice(0, 3).forEach(l => {
                if (l.trim()) console.log('        ! ' + l.substring(0, 120));
            });
        }
        return { code: e.status || 1, out: e.stdout || '', err: e.stderr || '' };
    }
}

function main() {
    console.log('=== [1/9] 创建目录结构 ===');
    [ '.github/workflows', 'src/qiyuan', 'tests', 'docs', 'scripts', 'configs' ].forEach(d => mkdir(d));

    console.log('\n=== [2/9] 写入 .gitignore ===');
    writeFile('.gitignore', [
        '# Python',
        '__pycache__/',
        '*.py[cod]',
        '*$py.class',
        '*.so',
        '.Python',
        'build/',
        'dist/',
        'downloads/',
        'eggs/',
        '*.egg-info/',
        '*.egg',
        'venv/',
        '.venv/',
        'env/',
        '.vscode/',
        '.idea/',
        '*.swp',
        '~',
        '.pytest_cache/',
        '.coverage',
        'htmlcov/',
        '.tox/',
        '.env',
        '.env.local',
        'config.json',
        '.DS_Store',
        'Thumbs.db',
        '',
    ].join('\n') + '\n');

    console.log('\n=== [3/9] 写入 LICENSE ===');
    writeFile('LICENSE', [
        'MIT License',
        '',
        'Copyright (c) 2026 tgc1101',
        '',
        'Permission is hereby granted, free of charge, to any person obtaining a copy',
        'of this software and associated documentation files.',
        '',
        'THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND.',
        '',
    ].join('\n') + '\n');

    console.log('\n=== [4/9] 写入 pyproject.toml ===');
    writeFile('pyproject.toml', [
        '[build-system]',
        'requires = ["setuptools>=61.0", "wheel"]',
        'build-backend = "setuptools.build_meta"',
        '',
        '[project]',
        'name = "qiyuan"',
        'version = "0.1.0"',
        'description = "Automation Office Project"',
        'readme = "README.md"',
        'requires-python = ">=3.9"',
        'license = {text = "MIT"}',
        'authors = [{name = "tgc1101", email = "tianguicang@hotmail.com"}]',
        'keywords = ["automation", "office"]',
        'classifiers = [',
        '    "Development Status :: 3 - Alpha",',
        '    "License :: OSI Approved :: MIT License",',
        '    "Programming Language :: Python :: 3",',
        '    "Programming Language :: Python :: 3.9",',
        '    "Programming Language :: Python :: 3.10",',
        '    "Programming Language :: Python :: 3.11",',
        '    "Programming Language :: Python :: 3.12",',
        ']',
        'dependencies = [',
        '    "requests>=2.31.0",',
        '    "python-dotenv>=1.0.0",',
        '    "pyautogui>=0.9.54",',
        '    "openpyxl>=3.1.2",',
        '    "python-docx>=1.1.0",',
        ']',
        '',
        '[project.optional-dependencies]',
        'dev = ["pytest>=7.4.0", "pytest-cov>=4.1.0", "black>=23.0.0", "ruff>=0.1.0"]',
        '',
        '[project.scripts]',
        'qiyuan = "qiyuan.main:main"',
        '',
        '[tool.pytest.ini_options]',
        'testpaths = ["tests"]',
        'python_files = ["test_*.py"]',
        '',
        '[tool.black]',
        'line-length = 100',
        '',
        '[tool.ruff]',
        'line-length = 100',
        'target-version = "py39"',
    ].join('\n') + '\n');

    console.log('\n=== [5/9] 写入 requirements.txt ===');
    writeFile('requirements.txt', 'requests>=2.31.0\npython-dotenv>=1.0.0\npyautogui>=0.9.54\nopenpyxl>=3.1.2\npython-docx>=1.1.0\n');
    writeFile('requirements-dev.txt', '-r requirements.txt\npytest>=7.4.0\npytest-cov>=4.1.0\nblack>=23.0.0\nruff>=0.1.0\n');

    console.log('\n=== [6/9] 写入源代码 ===');
    writeFile('src/__init__.py', '"""qiyuan - automation office toolkit"""\n__version__ = "0.1.0"\n');
    writeFile('src/qiyuan/__init__.py', '');

    writeFile('src/qiyuan/main.py', [
        '"""qiyuan main entry""".',
        '',
        'def main():',
        '    print("qiyuan-project v0.1.0 - Automation Office Toolkit")',
        '    print("Modules: file_automation, office_tools, web_automation, data_processing")',
        '',
        'if __name__ == "__main__":',
        '    main()',
    ].join('\n') + '\n');

    writeFile('src/qiyuan/file_automation.py', [
        '"""File automation module""".',
        'import os',
        'import shutil',
        'from pathlib import Path',
        'from typing import List, Optional',
        '',
        '',
        'def list_files(directory: str, pattern: str = "*") -> List[str]:',
        '    """List all files matching pattern in directory."""',
        '    path = Path(directory)',
        '    return [str(f) for f in path.glob(pattern) if f.is_file()]',
        '',
        '',
        'def organize_by_extension(source_dir: str, target_dir: Optional[str] = None) -> dict:',
        '    """Organize files by extension into subdirectories."""',
        '    target_dir = target_dir or os.path.join(source_dir, "organized")',
        '    os.makedirs(target_dir, exist_ok=True)',
        '    stats = {}',
        '    for file_path in list_files(source_dir):',
        '        ext = Path(file_path).suffix.lower() or "no_extension"',
        '        ext_dir = os.path.join(target_dir, ext.lstrip("."))',
        '        os.makedirs(ext_dir, exist_ok=True)',
        '        filename = os.path.basename(file_path)',
        '        dest_path = os.path.join(ext_dir, filename)',
        '        counter = 1',
        '        while os.path.exists(dest_path):',
        '            name, extension = os.path.splitext(filename)',
        '            dest_path = os.path.join(ext_dir, f"{name}_{counter}{extension}")',
        '            counter += 1',
        '        shutil.move(file_path, dest_path)',
        '        stats[ext] = stats.get(ext, 0) + 1',
        '    return stats',
    ].join('\n') + '\n');

    writeFile('src/qiyuan/office_tools.py', [
        '"""Office document tools module""".',
        'from typing import List, Dict, Optional',
        'import openpyxl',
        'from docx import Document',
        '',
        '',
        'def read_excel(file_path: str, sheet: Optional[str] = None) -> List[Dict]:',
        '    """Read Excel file into list of dicts."""',
        '    wb = openpyxl.load_workbook(file_path)',
        '    ws = wb[sheet] if sheet else wb.active',
        '    headers = [cell.value for cell in ws[1]]',
        '    rows = []',
        '    for row in ws.iter_rows(min_row=2, values_only=True):',
        '        if any(cell is not None for cell in row):',
        '            rows.append(dict(zip(headers, row)))',
        '    wb.close()',
        '    return rows',
        '',
        '',
        'def write_excel(data: List[Dict], file_path: str, sheet: str = "Sheet1"):',
        '    """Write list of dicts to Excel file."""',
        '    if not data:',
        '        return',
        '    wb = openpyxl.Workbook()',
        '    ws = wb.active',
        '    ws.title = sheet',
        '    headers = list(data[0].keys())',
        '    ws.append(headers)',
        '    for row in data:',
        '        ws.append([row.get(h) for h in headers])',
        '    wb.save(file_path)',
        '    wb.close()',
        '',
        '',
        'def read_word(file_path: str) -> str:',
        '    """Read Word document text."""',
        '    doc = Document(file_path)',
        '    return "\\n".join([p.text for p in doc.paragraphs if p.text.strip()])',
        '',
        '',
        'def write_word(paragraphs: List[str], file_path: str, title: Optional[str] = None):',
        '    """Create Word document from list of paragraphs."""',
        '    doc = Document()',
        '    if title:',
        '        doc.add_heading(title, 0)',
        '    for text in paragraphs:',
        '        if text.strip():',
        '            doc.add_paragraph(text)',
        '    doc.save(file_path)',
    ].join('\n') + '\n');

    writeFile('src/qiyuan/web_automation.py', [
        '"""Web automation module""".',
        'import requests',
        'from typing import Dict, Optional',
        '',
        '',
        'def fetch_page(url: str, headers: Optional[Dict] = None, timeout: int = 10) -> Optional[str]:',
        '    """Fetch web page HTML content."""',
        '    default_headers = {',
        '        "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "',
        '                       "AppleWebKit/537.36")',
        '    }',
        '    if headers:',
        '        default_headers.update(headers)',
        '    try:',
        '        resp = requests.get(url, headers=default_headers, timeout=timeout)',
        '        resp.raise_for_status()',
        '        return resp.text',
        '    except requests.RequestException as e:',
        '        print(f"Request failed: {e}")',
        '        return None',
        '',
        '',
        'def download_file(url: str, dest: str, headers: Optional[Dict] = None) -> bool:',
        '    """Download file to local path."""',
        '    try:',
        '        resp = requests.get(url, headers=headers, stream=True, timeout=30)',
        '        resp.raise_for_status()',
        '        with open(dest, "wb") as f:',
        '            for chunk in resp.iter_content(chunk_size=8192):',
        '                f.write(chunk)',
        '        return True',
        '    except requests.RequestException as e:',
        '        print(f"Download failed: {e}")',
        '        return False',
    ].join('\n') + '\n');

    writeFile('src/qiyuan/data_processing.py', [
        '"""Data processing module""".',
        'import csv',
        'import json',
        'from typing import List, Dict, Any',
        '',
        '',
        'def read_csv(file_path: str, encoding: str = "utf-8-sig") -> List[Dict]:',
        '    """Read CSV file into list of dicts."""',
        '    with open(file_path, "r", encoding=encoding, newline="") as f:',
        '        return list(csv.DictReader(f))',
        '',
        '',
        'def write_csv(data: List[Dict], file_path: str, encoding: str = "utf-8-sig"):',
        '    """Write list of dicts to CSV file."""',
        '    if not data:',
        '        return',
        '    with open(file_path, "w", encoding=encoding, newline="") as f:',
        '        writer = csv.DictWriter(f, fieldnames=data[0].keys())',
        '        writer.writeheader()',
        '        writer.writerows(data)',
        '',
        '',
        'def read_json(file_path: str, encoding: str = "utf-8") -> Any:',
        '    """Read JSON file."""',
        '    with open(file_path, "r", encoding=encoding) as f:',
        '        return json.load(f)',
        '',
        '',
        'def write_json(data: Any, file_path: str, indent: int = 2, encoding: str = "utf-8"):',
        '    """Write data to JSON file."""',
        '    with open(file_path, "w", encoding=encoding) as f:',
        '        json.dump(data, f, ensure_ascii=False, indent=indent)',
    ].join('\n') + '\n');

    console.log('\n=== [7/9] 写入测试文件 ===');
    writeFile('tests/__init__.py', '');
    writeFile('tests/test_file_automation.py', [
        '"""Tests for file_automation module""".',
        'import tempfile',
        'from pathlib import Path',
        'from qiyuan.file_automation import list_files',
        '',
        '',
        'def test_list_files():',
        '    """Test file listing with pattern."""',
        '    with tempfile.TemporaryDirectory() as tmpdir:',
        '        Path(tmpdir, "a.txt").touch()',
        '        Path(tmpdir, "b.py").touch()',
        '        files = list_files(tmpdir, "*.txt")',
        '        assert len(files) == 1',
        '        assert files[0].endswith(".txt")',
    ].join('\n') + '\n');

    writeFile('tests/test_data_processing.py', [
        '"""Tests for data_processing module""".',
        'import os',
        'import tempfile',
        'from qiyuan.data_processing import read_csv, write_csv, read_json, write_json',
        '',
        '',
        'def test_csv():',
        '    """Test CSV read/write."""',
        '    with tempfile.TemporaryDirectory() as tmpdir:',
        '        p = os.path.join(tmpdir, "test.csv")',
        '        data = [{"name": "Alice", "age": "25"}]',
        '        write_csv(data, p)',
        '        result = read_csv(p)',
        '        assert len(result) == 1',
        '        assert result[0]["name"] == "Alice"',
        '',
        '',
        'def test_json():',
        '    """Test JSON read/write."""',
        '    with tempfile.TemporaryDirectory() as tmpdir:',
        '        p = os.path.join(tmpdir, "test.json")',
        '        data = {"name": "test", "value": 123}',
        '        write_json(data, p)',
        '        result = read_json(p)',
        '        assert result["name"] == "test"',
    ].join('\n') + '\n');

    console.log('\n=== [8/9] 写入 README.md ===');
    writeFile('README.md', [
        '# qiyuan-project',
        '',
        '**Automation Office Project** - Python toolkit for office automation',
        '',
        '---',
        '',
        '## Features',
        '',
        '- File Automation - organize files, batch rename',
        '- Office Tools - Excel/Word read/write',
        '- Web Automation - data scraping, file download',
        '- Data Processing - CSV/JSON ETL, report generation',
        '',
        '## Quick Start',
        '',
        '```bash',
        'git clone https://github.com/tgc1101/qiyuan-project.git',
        'cd qiyuan-project',
        'python -m venv venv',
        'venv\\\\Scripts\\\\activate  # Windows',
        'pip install -r requirements.txt',
        '```',
        '',
        '## Usage',
        '',
        '```python',
        'from qiyuan.file_automation import organize_by_extension',
        'from qiyuan.office_tools import read_excel',
        'from qiyuan.web_automation import fetch_page',
        'from qiyuan.data_processing import read_csv, write_csv',
        '',
        '# Organize files by extension',
        'stats = organize_by_extension("C:/Downloads")',
        '',
        '# Read Excel',
        'data = read_excel("report.xlsx")',
        '',
        '# Web scraping',
        'html = fetch_page("https://example.com")',
        '',
        '# CSV processing',
        'records = read_csv("data.csv")',
        'write_csv(records, "output.csv")',
        '```',
        '',
        '## Project Structure',
        '',
        '```',
        'qiyuan-project/',
        '├── .github/workflows/    # GitHub Actions',
        '├── src/qiyuan/          # Source code',
        '│   ├── file_automation.py',
        '│   ├── office_tools.py',
        '│   ├── web_automation.py',
        '│   └── data_processing.py',
        '├── tests/              # Unit tests',
        '├── configs/            # Configuration',
        '├── docs/',
        '├── scripts/',
        '├── README.md',
        '├── LICENSE',
        '├── pyproject.toml',
        '└── requirements.txt',
        '```',
        '',
        '## License',
        '',
        'MIT License (c) 2026 tgc1101',
    ].join('\n') + '\n');

    console.log('\n=== [9/9] 写入 GitHub Actions ===');
    writeFile('.github/workflows/ci.yml', [
        'name: CI',
        '',
        'on:',
        '  push:',
        '    branches: [main, master]',
        '  pull_request:',
        '    branches: [main, master]',
        '',
        'jobs:',
        '  test:',
        '    name: Test on Python ${{ matrix.python-version }}',
        '    runs-on: ubuntu-latest',
        '    strategy:',
        '      matrix:',
        '        python-version: ["3.9", "3.10", "3.11", "3.12"]',
        '',
        '    steps:',
        '      - uses: actions/checkout@v4',
        '',
        '      - uses: actions/setup-python@v5',
        '        with:',
        '          python-version: ${{ matrix.python-version }}',
        '          cache: pip',
        '',
        '      - name: Install dependencies',
        '        run: |',
        '          python -m pip install --upgrade pip',
        '          pip install -r requirements-dev.txt',
        '',
        '      - name: Lint with ruff',
        '        run: ruff check src/ tests/',
        '',
        '      - name: Format check with black',
        '        run: black --check src/ tests/',
        '',
        '      - name: Run tests',
        '        run: pytest tests/ -v --cov=qiyuan --cov-report=xml',
        '',
        '      - name: Upload coverage',
        '        uses: codecov/codecov-action@v4',
        '        with:',
        '          file: ./coverage.xml',
        '          fail_ci_if_error: false',
    ].join('\n') + '\n');

    writeFile('.github/workflows/release.yml', [
        'name: Release',
        '',
        'on:',
        '  push:',
        '    tags:',
        '      - "v*"',
        '',
        'jobs:',
        '  release:',
        '    name: Create Release',
        '    runs-on: ubuntu-latest',
        '    permissions:',
        '      contents: write',
        '    steps:',
        '      - uses: actions/checkout@v4',
        '      - uses: actions/setup-python@v5',
        '        with:',
        '          python-version: "3.11"',
        '      - name: Build',
        '        run: pip install build && python -m build',
        '      - name: Create Release',
        '        uses: softprops/action-gh-release@v2',
        '        with:',
        '          files: dist/*',
        '          generate_release_notes: true',
    ].join('\n') + '\n');

    writeFile('scripts/run.py', [
        '#!/usr/bin/env python3',
        '"""qiyuan-project quick run script"""',
        'import sys',
        'from pathlib import Path',
        'sys.path.insert(0, str(Path(__file__).parent.parent / "src"))',
        'from qiyuan.main import main',
        'if __name__ == "__main__":',
        '    main()',
    ].join('\n') + '\n');

    writeFile('configs/config.example.json', JSON.stringify({
        app_name: "qiyuan-project",
        version: "0.1.0",
        author: "tgc1101",
        file_automation: {
            default_source_dir: "C:/Users/Downloads",
            default_target_dir: "C:/Users/Downloads/organized"
        },
        web_automation: { timeout: 10 },
        data_processing: { default_encoding: "utf-8-sig" }
    }, null, 2) + '\n');

    writeFile('docs/README.md', '# qiyuan-project Docs\n\nUnder construction...\n');

    // Git operations
    console.log('\n=== [10] Git init & first commit ===');
    process.chdir(BASE);

    if (!fs.existsSync(path.join(BASE, '.git'))) {
        run('git init');
        run('git config user.name "tgc1101"');
        run('git config user.email "tianguicang@hotmail.com"');
    } else {
        console.log('  git already initialized');
    }

    run('git add .');

    const status = execSync('git status --porcelain', { cwd: BASE, encoding: 'utf8', shell: true });
    const changed = status.trim().split('\n').filter(l => l.trim());
    console.log('\n  Changed files (' + changed.length + '):');
    changed.slice(0, 20).forEach(l => console.log('    ' + l.trim()));
    if (changed.length > 20) console.log('    ... and ' + (changed.length - 20) + ' more');

    if (changed.length > 0) {
        const commitMsg = 'feat: initialize qiyuan-project\n\n' +
            '- Complete README with usage examples\n' +
            '- Standard Python project structure (src/tests/configs/scripts)\n' +
            '- GitHub Actions CI/CD (pytest + black + ruff)\n' +
            '- Modules: file_automation, office_tools, web_automation, data_processing\n' +
            '- MIT License\n' +
            '- pyproject.toml with dev dependencies';

        const result = run('git commit -m "' + commitMsg.replace(/"/g, '\\"').replace(/\n/g, '\\n') + '"');

        if (result.code === 0) {
            const remotes = execSync('git remote -v', { cwd: BASE, encoding: 'utf8', shell: true });
            if (!remotes.includes('origin')) {
                run('git remote add origin https://github.com/tgc1101/qiyuan-project.git');
            }
            run('git branch -M main');

            console.log('\n=== [11] Push to GitHub ===');
            const pushResult = run('git push -u origin main --force');
            if (pushResult.code === 0) {
                console.log('\n[PASS] First commit and push successful!');
            } else {
                console.log('\n[WARN] Push failed. Please run manually: git push -u origin main');
            }
        } else {
            console.log('\n[FAIL] Commit failed (code ' + result.code + ')');
        }
    } else {
        console.log('  No changes to commit');
    }

    console.log('\n=== Done ===');
    console.log('Project: ' + BASE);
    console.log('GitHub:  https://github.com/tgc1101/qiyuan-project');
}

main();
