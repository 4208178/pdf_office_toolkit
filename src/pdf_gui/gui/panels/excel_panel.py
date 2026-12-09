"""PDF 转 Excel 面板。"""

from pathlib import Path

from ...core import pdf_to_excel
from ...workers import Job
from .base import PanelBase


class ExcelPanel(PanelBase):
    name = "excel"
    title_key = "excel_title"
    multi_file = True

    def build_params(self, parent):
        self._labeled_slider(parent, "dpi", "excel_dpi", 72, 300, 150,
                             steps=228, fmt=int)

    def make_jobs(self, files, out_dir):
        rule = self.conflict_rule
        jobs, skipped = [], []
        for f in files:
            f = Path(f)
            out = out_dir / f"{f.stem}.xlsx"
            resolved = None
            if rule == "skip" and out.exists():
                skipped.append(f.name)
                continue
            elif rule != "overwrite" and out.exists():
                resolved = out
                stem, suffix = out.stem, out.suffix
                i = 1
                while True:
                    cand = out.with_name(f"{stem}({i}){suffix}")
                    if not cand.exists():
                        resolved = cand
                        break
                    i += 1
            target = resolved if resolved else out
            jobs.append(Job(pdf_to_excel, {
                "src": f, "out_path": target,
                "dpi": int(float(self.state.get("dpi", 150))),
            }, label=f.name))
        return jobs, skipped
