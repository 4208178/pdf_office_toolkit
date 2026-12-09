"""PDF 转 Excel：PyMuPDF 提取文本，openpyxl 生成 .xlsx。"""

from pathlib import Path

from .types import CancelCB, ProgressCB, TaskResult


def pdf_to_excel(src, out_path, dpi=150,
                 progress_cb: ProgressCB | None = None,
                 cancel_cb: CancelCB | None = None) -> TaskResult:
    src, out_path = Path(src), Path(out_path)
    try:
        import pymupdf
        from openpyxl import Workbook
        from openpyxl.styles import Font, Alignment
    except ImportError as e:
        return TaskResult(False, [], f"缺少依赖库: {e}")

    try:
        doc = pymupdf.open(str(src))
        if len(doc) == 0:
            return TaskResult(False, [], f"{src.name} 无页面或已加密")
    except Exception as e:
        return TaskResult(False, [], f"{src.name} 已加密或无法读取: {e}")

    wb = Workbook()
    ws = wb.active
    ws.title = "PDF内容"
    header_font = Font(bold=True, size=12)
    ws.cell(row=1, column=1, value="页码").font = header_font
    ws.cell(row=1, column=2, value="内容").font = header_font
    ws.column_dimensions['A'].width = 8
    ws.column_dimensions['B'].width = 80

    total = len(doc)
    for i in range(total):
        if cancel_cb and cancel_cb():
            return TaskResult(False, [], "已取消", cancelled=True)
        page = doc[i]
        text = page.get_text("text")
        ws.cell(row=i + 2, column=1, value=i + 1)
        ws.cell(row=i + 2, column=2, value=text)
        ws.cell(row=i + 2, column=2).alignment = Alignment(wrap_text=True)
        if progress_cb:
            progress_cb(i + 1, total, str(src))

    try:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        wb.save(str(out_path))
    except Exception as e:
        return TaskResult(False, [], f"保存失败: {e}")

    return TaskResult(True, [out_path])
