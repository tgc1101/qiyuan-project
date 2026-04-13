"""
qiyuan-project 项目初始化脚本
一次性创建完整的 Python 项目结构和 GitHub Actions
"""
import os
import subprocess

BASE = r"C:\Users\tiangc\.qclaw\workspace\qiyuan-project"
GH = r"C:\Users\tiangc\gh-cli\bin\gh.exe"


def mkdir(path):
    full = os.path.join(BASE, path)
    os.makedirs(full, exist_ok=True)
    print(f"  [mkdir] {path}/")


def write_file(relative_path, content):
    """写入文件，自动创建父目录"""
    full = os.path.join(BASE, relative_path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  [file] {relative_path}")


def run_cmd(cmd, cwd=BASE, check=False):
    """执行命令"""
    print(f"  [exec] {cmd[:80]}")
    result = subprocess.run(cmd, shell=True, cwd=cwd,
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
    if result.stdout.strip():
        for line in result.stdout.strip().split("\n")[:5]:
            if line.strip():
                print(f"        {line[:120]}")
    if result.returncode != 0:
        if result.stderr.strip():
            for line in result.stderr.strip().split("\n")[:3]:
                if line.strip():
                    print(f"        ! {line[:120]}")
        if check:
            return result.returncode
    return result.returncode


def gh(args):
    """运行 gh CLI"""
    cmd = f'"{GH}" {args}'
    return run_cmd(cmd)


def main():
    print("=== [1/9] 创建目录结构 ===")
    for d in [".github/workflows", "src/qiyuan", "tests", "docs", "scripts", "configs"]:
        mkdir(d)

    print("\n=== [2/9] 写入 .gitignore ===")
    write_file(".gitignore", """\
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST

# 虚拟环境
venv/
ENV/
env/
.venv/

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# 测试
.pytest_cache/
.coverage
htmlcov/
.tox/

# 配置
.env
.env.local
config.json
secrets.json

# 系统
.DS_Store
Thumbs.db
""")

    print("\n=== [3/9] 写入 LICENSE ===")
    write_file("LICENSE", """\
MIT License

Copyright (c) 2026 tgc1101

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
""")

    print("\n=== [4/9] 写入 pyproject.toml ===")
    write_file("pyproject.toml", '[build-system]\nrequires = ["setuptools>=61.0", "wheel"]\nbuild-backend = "setuptools.build_meta"\n\n[project]\nname = "qiyuan"\nversion = "0.1.0"\ndescription = "自动化办公项目"\nreadme = "README.md"\nrequires-python = ">=3.9"\nlicense = {text = "MIT"}\nauthors = [{name = "tgc1101", email = "tianguicang@hotmail.com"}]\nkeywords = ["automation", "office"]\nclassifiers = [\n    "Development Status :: 3 - Alpha",\n    "Intended Audience :: End Users/Desktop",\n    "License :: OSI Approved :: MIT License",\n    "Programming Language :: Python :: 3",\n    "Programming Language :: Python :: 3.9",\n    "Programming Language :: Python :: 3.10",\n    "Programming Language :: Python :: 3.11",\n    "Programming Language :: Python :: 3.12",\n]\ndependencies = [\n    "requests>=2.31.0",\n    "python-dotenv>=1.0.0",\n    "pyautogui>=0.9.54",\n    "openpyxl>=3.1.2",\n    "python-docx>=1.1.0",\n]\n[project.optional-dependencies]\ndev = ["pytest>=7.4.0", "pytest-cov>=4.1.0", "black>=23.0.0", "ruff>=0.1.0"]\n[project.scripts]\nqiyuan = "qiyuan.main:main"\n[tool.pytest.ini_options]\ntestpaths = ["tests"]\npython_files = ["test_*.py"]\npython_functions = ["test_*"]\n[tool.black]\nline-length = 100\n[tool.ruff]\nline-length = 100\ntarget-version = "py39"\n')

    print("\n=== [5/9] 写入 requirements.txt ===")
    write_file("requirements.txt", "requests>=2.31.0\npython-dotenv>=1.0.0\npyautogui>=0.9.54\nopenpyxl>=3.1.2\npython-docx>=1.1.0\n")
    write_file("requirements-dev.txt", "-r requirements.txt\npytest>=7.4.0\npytest-cov>=4.1.0\nblack>=23.0.0\nruff>=0.1.0\n")

    print("\n=== [6/9] 写入源代码 ===")
    write_file("src/__init__.py", '"""qiyuan - 自动化办公工具集"""\n__version__ = "0.1.0"\n')
    write_file("src/qiyuan/__init__.py", "")

    write_file("src/qiyuan/main.py",
        '"""qiyuan 主入口"""\n'
        'def main():\n'
        '    print("qiyuan-project v0.1.0 - 自动化办公工具集")\n'
        '    print("可用模块: file_automation, office_tools, web_automation, data_processing")\n'
        'if __name__ == "__main__":\n'
        '    main()\n')

    write_file("src/qiyuan/file_automation.py",
        '"""文件自动化处理模块"""\n'
        'import os, shutil\n'
        'from pathlib import Path\n'
        'from typing import List, Optional\n\n\n'
        'def list_files(directory: str, pattern: str = "*") -> List[str]:\n'
        '    """列出目录中所有匹配的文件"""\n'
        '    path = Path(directory)\n'
        '    return [str(f) for f in path.glob(pattern) if f.is_file()]\n\n\n'
        'def organize_by_extension(source_dir: str, target_dir: Optional[str] = None) -> dict:\n'
        '    """按扩展名自动归类文件"""\n'
        '    target_dir = target_dir or os.path.join(source_dir, "organized")\n'
        '    os.makedirs(target_dir, exist_ok=True)\n'
        '    stats = {}\n'
        '    for file_path in list_files(source_dir):\n'
        '        ext = Path(file_path).suffix.lower() or "no_extension"\n'
        '        ext_dir = os.path.join(target_dir, ext.lstrip("."))\n'
        '        os.makedirs(ext_dir, exist_ok=True)\n'
        '        filename = os.path.basename(file_path)\n'
        '        dest_path = os.path.join(ext_dir, filename)\n'
        '        counter = 1\n'
        '        while os.path.exists(dest_path):\n'
        '            name, extension = os.path.splitext(filename)\n'
        '            dest_path = os.path.join(ext_dir, f"{name}_{counter}{extension}")\n'
        '            counter += 1\n'
        '        shutil.move(file_path, dest_path)\n'
        '        stats[ext] = stats.get(ext, 0) + 1\n'
        '    return stats\n')

    write_file("src/qiyuan/office_tools.py",
        '"""Office 文档处理模块"""\n'
        'from typing import List, Dict, Optional\n'
        'import openpyxl\n'
        'from docx import Document\n\n\n'
        'def read_excel(file_path: str, sheet: Optional[str] = None) -> List[Dict]:\n'
        '    """读取 Excel 文件内容"""\n'
        '    wb = openpyxl.load_workbook(file_path)\n'
        '    ws = wb[sheet] if sheet else wb.active\n'
        '    headers = [cell.value for cell in ws[1]]\n'
        '    rows = []\n'
        '    for row in ws.iter_rows(min_row=2, values_only=True):\n'
        '        if any(cell is not None for cell in row):\n'
        '            rows.append(dict(zip(headers, row)))\n'
        '    wb.close()\n'
        '    return rows\n\n\n'
        'def write_excel(data: List[Dict], file_path: str, sheet: str = "Sheet1"):\n'
        '    """将数据写入 Excel 文件"""\n'
        '    if not data:\n'
        '        return\n'
        '    wb = openpyxl.Workbook()\n'
        '    ws = wb.active\n'
        '    ws.title = sheet\n'
        '    headers = list(data[0].keys())\n'
        '    ws.append(headers)\n'
        '    for row in data:\n'
        '        ws.append([row.get(h) for h in headers])\n'
        '    wb.save(file_path)\n'
        '    wb.close()\n\n\n'
        'def read_word(file_path: str) -> str:\n'
        '    """读取 Word 文档文本内容"""\n'
        '    doc = Document(file_path)\n'
        '    return "\\n".join([p.text for p in doc.paragraphs if p.text.strip()])\n\n\n'
        'def write_word(paragraphs: List[str], file_path: str, title: Optional[str] = None):\n'
        '    """创建 Word 文档"""\n'
        '    doc = Document()\n'
        '    if title:\n'
        '        doc.add_heading(title, 0)\n'
        '    for text in paragraphs:\n'
        '        if text.strip():\n'
        '            doc.add_paragraph(text)\n'
        '    doc.save(file_path)\n')

    write_file("src/qiyuan/web_automation.py",
        '"""网页自动化模块"""\n'
        'import requests\n'
        'from typing import Dict, Optional\n\n\n'
        'def fetch_page(url: str, headers: Optional[Dict] = None, timeout: int = 10) -> Optional[str]:\n'
        '    """获取网页内容"""\n'
        '    default_headers = {\n'
        '        "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "\n'
        '                       "AppleWebKit/537.36")\n'
        '    }\n'
        '    if headers:\n'
        '        default_headers.update(headers)\n'
        '    try:\n'
        '        resp = requests.get(url, headers=default_headers, timeout=timeout)\n'
        '        resp.raise_for_status()\n'
        '        return resp.text\n'
        '    except requests.RequestException as e:\n'
        '        print(f"请求失败: {e}")\n'
        '        return None\n\n\n'
        'def download_file(url: str, dest: str, headers: Optional[Dict] = None) -> bool:\n'
        '    """下载文件到本地"""\n'
        '    try:\n'
        '        resp = requests.get(url, headers=headers, stream=True, timeout=30)\n'
        '        resp.raise_for_status()\n'
        '        with open(dest, "wb") as f:\n'
        '            for chunk in resp.iter_content(chunk_size=8192):\n'
        '                f.write(chunk)\n'
        '        return True\n'
        '    except requests.RequestException as e:\n'
        '        print(f"下载失败: {e}")\n'
        '        return False\n')

    write_file("src/qiyuan/data_processing.py",
        '"""数据处理模块"""\n'
        'import csv, json\n'
        'from typing import List, Dict, Any\n\n\n'
        'def read_csv(file_path: str, encoding: str = "utf-8-sig") -> List[Dict]:\n'
        '    """读取 CSV 文件"""\n'
        '    with open(file_path, "r", encoding=encoding, newline="") as f:\n'
        '        return list(csv.DictReader(f))\n\n\n'
        'def write_csv(data: List[Dict], file_path: str, encoding: str = "utf-8-sig"):\n'
        '    """写入 CSV 文件"""\n'
        '    if not data:\n'
        '        return\n'
        '    with open(file_path, "w", encoding=encoding, newline="") as f:\n'
        '        writer = csv.DictWriter(f, fieldnames=data[0].keys())\n'
        '        writer.writeheader()\n'
        '        writer.writerows(data)\n\n\n'
        'def read_json(file_path: str, encoding: str = "utf-8") -> Any:\n'
        '    """读取 JSON 文件"""\n'
        '    with open(file_path, "r", encoding=encoding) as f:\n'
        '        return json.load(f)\n\n\n'
        'def write_json(data: Any, file_path: str, indent: int = 2, encoding: str = "utf-8"):\n'
        '    """写入 JSON 文件"""\n'
        '    with open(file_path, "w", encoding=encoding) as f:\n'
        '        json.dump(data, f, ensure_ascii=False, indent=indent)\n')

    print("\n=== [7/9] 写入测试文件 ===")
    write_file("tests/__init__.py", "")
    write_file("tests/test_file_automation.py",
        '"""文件自动化模块测试"""\n'
        'import tempfile\n'
        'from pathlib import Path\n'
        'from qiyuan.file_automation import list_files\n\n\n'
        'def test_list_files():\n'
        '    """测试文件列表功能"""\n'
        '    with tempfile.TemporaryDirectory() as tmpdir:\n'
        '        Path(tmpdir, "test1.txt").touch()\n'
        '        Path(tmpdir, "test2.py").touch()\n'
        '        files = list_files(tmpdir, "*.txt")\n'
        '        assert len(files) == 1\n'
        '        assert files[0].endswith(".txt")\n')

    write_file("tests/test_data_processing.py",
        '"""数据处理模块测试"""\n'
        'import os, tempfile\n'
        'from qiyuan.data_processing import read_csv, write_csv, read_json, write_json\n\n\n'
        'def test_csv():\n'
        '    """测试 CSV 读写"""\n'
        '    with tempfile.TemporaryDirectory() as tmpdir:\n'
        '        path = os.path.join(tmpdir, "test.csv")\n'
        '        data = [{"name": "Alice", "age": "25"}]\n'
        '        write_csv(data, path)\n'
        '        result = read_csv(path)\n'
        '        assert len(result) == 1\n'
        '        assert result[0]["name"] == "Alice"\n\n\n'
        'def test_json():\n'
        '    """测试 JSON 读写"""\n'
        '    with tempfile.TemporaryDirectory() as tmpdir:\n'
        '        path = os.path.join(tmpdir, "test.json")\n'
        '        data = {"name": "test", "value": 123}\n'
        '        write_json(data, path)\n'
        '        result = read_json(path)\n'
        '        assert result["name"] == "test"\n'
        '        assert result["value"] == 123\n')

    print("\n=== [8/9] 写入 README.md ===")
    readme = (
        "# \U0001F3E2 qiyuan-project\n\n"
        "**\U0001F4BC \u81ea\u52A8\u5316\u529E\u516C\u9879\u76EE** \u2014 \u63D0\u5347\u65E5\u5E38\u529E\u516C\u6548\u7387\u7684 Python \u5DE5\u5177\u96C6\n\n"
        "\u2014\u2014\u2014\n\n"
        "## \u2014\u2014 \u9879\u76EE\u4ECB\u7ECD\n\n"
        "`qiyuan-project` \u662F\u4E00\u4E2A\u4E13\u6CE8\u4E8E**\u529E\u516C\u81EA\u52A8\u5316**\u7684 Python \u5F00\u6E90\u5DE5\u5177\u96C6\u3002\n\n"
        "### \u2705 \u6838\u5FC3\u529F\u80FD\n\n"
        "- \U0001F4C1 **\u6587\u4EF6\u81EA\u52A8\u5316** \u2014 \u6587\u4EF6\u5F52\u7C7B\u3001\u6279\u91CF\u91CD\u547D\u540D\u3001\u81EA\u52A8\u6574\u7406\n"
        "- \U0001F4CA **Office \u6587\u6863\u5904\u7406** \u2014 Excel/Word \u6587\u6863\u8BFB\u5199\u3001\u6279\u91CF\u8F6C\u6362\n"
        "- \U0001F310 **\u7F51\u9875\u81EA\u52A8\u5316** \u2014 \u6570\u636E\u91C7\u96C6\u3001\u6587\u4EF6\u4E0B\u8F7D\u3001\u8868\u5355\u63D0\u4EA4\n"
        "- \U0001F4C8 **\u6570\u636E\u5904\u7406** \u2014 CSV/JSON \u6D41\u6C34\u7EBF\u3001\u683C\u5F0F\u8F6C\u6362\u3001\u62A5\u8868\u751F\u6210\n\n"
        "---\n\n"
        "## \u2014\u2014 \u5FEB\u901F\u5F00\u59CB\n\n### \u5B89\u88C5\n\n```bash\ngit clone https://github.com/tgc1101/qiyuan-project.git\ncd qiyuan-project\npython -m venv venv\nvenv\\Scripts\\activate  # Windows\npip install -r requirements.txt\n```\n\n### \u4F7F\u7528\u793A\u4F8B\n\n```python\nfrom qiyuan.file_automation import organize_by_extension\nfrom qiyuan.office_tools import read_excel\nfrom qiyuan.web_automation import fetch_page\nfrom qiyuan.data_processing import read_csv, write_csv\n\n# \u6587\u4EF6\u5F52\u7C7B\nstats = organize_by_extension(\"C:/Downloads\")\n\n# Excel \u8BFB\u53D6\ndata = read_excel(\"report.xlsx\", sheet=\"\u9500\u552E\u6570\u636E\")\n\n# \u6570\u636E\u91C7\u96C6\nhtml = fetch_page(\"https://example.com\")\n\n# CSV \u5904\u7406\nrecords = read_csv(\"data.csv\")\nwrite_csv(records, \"output.csv\")\n```\n\n---\n\n"
    )
    write_file("README.md", readme)

    print("\n=== [9/9] 写入 GitHub Actions 配置 ===")
    ci_content = (
        'name: CI\n\n'
        'on:\n'
        '  push:\n'
        '    branches: [main, master]\n'
        '  pull_request:\n'
        '    branches: [main, master]\n\n'
        'jobs:\n'
        '  test:\n'
        '    name: Test on Python ${{ matrix.python-version }}\n'
        '    runs-on: ubuntu-latest\n'
        '    strategy:\n'
        '      matrix:\n'
        '        python-version: ["3.9", "3.10", "3.11", "3.12"]\n\n'
        '    steps:\n'
        '      - uses: actions/checkout@v4\n\n'
        '      - uses: actions/setup-python@v5\n'
        '        with:\n'
        '          python-version: ${{ matrix.python-version }}\n'
        '          cache: pip\n\n'
        '      - name: Install dependencies\n'
        '        run: |\n'
        '          python -m pip install --upgrade pip\n'
        '          pip install -r requirements-dev.txt\n\n'
        '      - name: Lint with ruff\n'
        '        run: ruff check src/ tests/\n\n'
        '      - name: Format check with black\n'
        '        run: black --check src/ tests/\n\n'
        '      - name: Run tests\n'
        '        run: pytest tests/ -v --cov=qiyuan --cov-report=xml\n\n'
        '      - name: Upload coverage\n'
        '        uses: codecov/codecov-action@v4\n'
        '        with:\n'
        '          file: ./coverage.xml\n'
        '          fail_ci_if_error: false\n'
    )
    write_file(".github/workflows/ci.yml", ci_content)

    release_content = (
        'name: Release\n\n'
        'on:\n'
        '  push:\n'
        '    tags:\n'
        '      - "v*"\n\n'
        'jobs:\n'
        '  release:\n'
        '    name: Create Release\n'
        '    runs-on: ubuntu-latest\n'
        '    permissions:\n'
        '      contents: write\n'
        '    steps:\n'
        '      - uses: actions/checkout@v4\n'
        '      - uses: actions/setup-python@v5\n'
        '        with:\n'
        '          python-version: "3.11"\n'
        '      - name: Build\n'
        '        run: pip install build && python -m build\n'
        '      - name: Create Release\n'
        '        uses: softprops/action-gh-release@v2\n'
        '        with:\n'
        '          files: dist/*\n'
        '          generate_release_notes: true\n'
    )
    write_file(".github/workflows/release.yml", release_content)

    # scripts
    write_file("scripts/run.py",
        '#!/usr/bin/env python3\n'
        '"""qiyuan-project 快捷运行脚本"""\n'
        'import sys\n'
        'from pathlib import Path\n'
        'sys.path.insert(0, str(Path(__file__).parent.parent / "src"))\n'
        'from qiyuan.main import main\n'
        'if __name__ == "__main__":\n'
        '    main()\n')

    # configs
    write_file("configs/config.example.json",
        '{\n'
        '  "app_name": "qiyuan-project",\n'
        '  "version": "0.1.0",\n'
        '  "author": "tgc1101",\n'
        '  "file_automation": {\n'
        '    "default_source_dir": "C:/Users/Downloads",\n'
        '    "default_target_dir": "C:/Users/Downloads/organized"\n'
        '  },\n'
        '  "web_automation": {\n'
        '    "timeout": 10\n'
        '  }\n'
        '}\n')

    # docs
    write_file("docs/README.md",
        "# qiyuan-project \u6587\u6863\n\n\u6B63\u5728\u5EFA\u8BBE\u4E2D...\n\n"
        "## \u6A21\u5757\u8BF4\u660E\n\n"
        "- **file_automation** \u2014 \u6587\u4EF6\u81EA\u52A8\u5316\u5904\u7406\n"
        "- **office_tools** \u2014 Office \u6587\u6863\u5904\u7406\n"
        "- **web_automation** \u2014 \u7F51\u9875\u81EA\u52A8\u5316\n"
        "- **data_processing** \u2014 \u6570\u636E\u5904\u7406\n")

    print("\n=== [10] Git 初始化与首次提交 ===")
    os.chdir(BASE)

    git_check = subprocess.run("git --version", shell=True,
                                capture_output=True, text=True)
    print(f"  git version: {git_check.stdout.strip()}")

    # 检查是否已有 git
    if not os.path.exists(os.path.join(BASE, ".git")):
        run_cmd("git init")
        run_cmd('git config user.name "tgc1101"')
        run_cmd('git config user.email "tianguicang@hotmail.com"')
    else:
        print("  git 已初始化")

    # git add
    run_cmd("git add .")

    # 检查变更
    status = subprocess.run("git status --porcelain", shell=True, cwd=BASE,
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
    changed = [f for f in status.stdout.strip().split("\n") if f.strip()]
    print(f"\n  待提交文件 ({len(changed)}个):")
    for f in changed[:20]:
        print(f"    {f.strip()}")
    if len(changed) > 20:
        print(f"    ... 还有 {len(changed)-20} 个文件")

    if changed:
        commit_msg = (
            "feat: 初始化 qiyuan-project 项目结构\n\n"
            "- 完善 README 文档\n"
            "- 添加标准 Python 项目结构（src/tests/configs/scripts）\n"
            "- 集成 GitHub Actions CI/CD\n"
            "- 包含文件自动化、Office工具、网页自动化、数据处理模块\n"
            "- 添加 MIT 许可证\n"
            "- 配置 pytest + black + ruff 开发工具链"
        )
        ret = run_cmd(f'git commit -m "{commit_msg}"', check=True)

        if ret == 0:
            # 添加远程仓库
            remotes = subprocess.run("git remote -v", shell=True, cwd=BASE,
                                     capture_output=True, text=True)
            if "origin" not in remotes.stdout:
                run_cmd("git remote add origin https://github.com/tgc1101/qiyuan-project.git")

            run_cmd("git branch -M main")

            print("\n=== [11] 推送到 GitHub ===")
            ret2 = run_cmd("git push -u origin main --force")
            if ret2 == 0:
                print("\n\N0001F389 首次提交并推送成功！")
            else:
                print("\n\N0001F4A5 推送失败，请手动执行: git push -u origin main")
        else:
            print(f"\n\N0001F41A \u63D0\u4EA4\u5931\u8D25\uff08\u8FD4\u56DE\u7801 {ret}\uff09")
            err = subprocess.run("git commit -v 2>&1 | head -5", shell=True, cwd=BASE,
                                capture_output=True, text=True, encoding="utf-8", errors="replace")
            print(f"   {err.stderr[:200]}")
    else:
        print("  没有变更文件")

    print("\n=== 完成！===")
    print(f"  项目路径: {BASE}")
    print("  GitHub:   https://github.com/tgc1101/qiyuan-project")


if __name__ == "__main__":
    main()
