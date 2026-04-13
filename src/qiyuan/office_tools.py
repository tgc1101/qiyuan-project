"""Office document tools module""".
from typing import List, Dict, Optional
import openpyxl
from docx import Document


def read_excel(file_path: str, sheet: Optional[str] = None) -> List[Dict]:
    """Read Excel file into list of dicts."""
    wb = openpyxl.load_workbook(file_path)
    ws = wb[sheet] if sheet else wb.active
    headers = [cell.value for cell in ws[1]]
    rows = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        if any(cell is not None for cell in row):
            rows.append(dict(zip(headers, row)))
    wb.close()
    return rows


def write_excel(data: List[Dict], file_path: str, sheet: str = "Sheet1"):
    """Write list of dicts to Excel file."""
    if not data:
        return
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = sheet
    headers = list(data[0].keys())
    ws.append(headers)
    for row in data:
        ws.append([row.get(h) for h in headers])
    wb.save(file_path)
    wb.close()


def read_word(file_path: str) -> str:
    """Read Word document text."""
    doc = Document(file_path)
    return "\n".join([p.text for p in doc.paragraphs if p.text.strip()])


def write_word(paragraphs: List[str], file_path: str, title: Optional[str] = None):
    """Create Word document from list of paragraphs."""
    doc = Document()
    if title:
        doc.add_heading(title, 0)
    for text in paragraphs:
        if text.strip():
            doc.add_paragraph(text)
    doc.save(file_path)
