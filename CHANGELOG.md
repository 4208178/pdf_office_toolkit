# CHANGELOG

## v1.0.0 (2026-12-09)

### 新增功能
- PDF转Word（独家）：PyMuPDF提取文本 + python-docx生成.docx
- PDF转Excel（独家）：PyMuPDF提取文本 + openpyxl生成.xlsx

### Bug修复
- pypdf 7.0.0兼容：PdfWriter() → PdfWriter(clone_from=reader)（4文件6处）
  - watermark.py（水印/盖章）
  - split.py（拆分）
  - secure.py（加密+解密）
  - paging_seal.py（骑缝章）
- 页码范围支持：parse_page_spec增加"1-3"范围解析

### 品牌改造
- app_meta.json：版权改为"© 2026 @2026 大耳朵"
- 关于对话框：联系方式+开源声明，去掉可点击链接
- 新增contact字段：email=4208178@qq.com, wechat=w-z338899

### 打包
- PyInstaller独立exe（97MB）
- bat→VBS→exe启动链（GBK编码，无CMD窗口）
- 15/15功能测试全通过
