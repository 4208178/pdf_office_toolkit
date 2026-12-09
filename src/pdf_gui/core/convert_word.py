"""PDF 转 Word：PyMuPDF 提取文本，python-docx 生成 .docx。"""

from pathlib import Path

from .types import CancelCB, ProgressCB, TaskResult


def pdf_to_word(src, out_path, dpi=150,
                progress_cb: ProgressCB | None = None,
                cancel_cb: CancelCB | None = None) -> TaskResult:
    src, out_path = Path(src), Path(out_path)
    try:
        import pymupdf
        from docx import Document
        from docx.shared import Pt
    except ImportError as e:
        return TaskResult(False, [], f"缺少依赖库: {e}")

    try:
        doc = pymupdf.open(str(src))
        if len(doc) == 0:
            return TaskResult(False, [], f"{src.name} 无页面或已加密")
    except Exception as e:
        return TaskResult(False, [], f"{src.name} 已加密或无法读取: {e}")

    word_doc = Document()
    style = word_doc.styles['Normal']
    style.font.name = '宋体'
    style.font.size = Pt(12)

    total = len(doc)
    for i in range(total):
        if cancel_cb and cancel_cb():
            return TaskResult(False, [], "已取消", cancelled=True)
        page = doc[i]
        text = page.get_text("text")
        if text.strip():
            word_doc.add_paragraph(text)
        if i < total - 1:
            word_doc.add_page_break()
        if progress_cb:
            progress_cb(i + 1, total, str(src))

    try:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        word_doc.save(str(out_path))
    except Exception as e:
        return TaskResult(False, [], f"保存失败: {e}")

    return TaskResult(True, [out_path])
