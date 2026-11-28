# S1-07 — Experiment Environment

| Item | Actual value |
|---|---|
| Date | 2026-11-28 |
| Operating system | Debian GNU/Linux 13 (trixie) |
| CPU | 2 cores |
| RAM | 1.9 GiB total |
| Free disk at start | 21 GB |
| Python | 3.12.16 |
| Virtual environment | `.venv-exp/` (local only, not committed) |
| Docling | 2.154.0 |
| docling-core | 2.108.0 |
| PyTorch | 2.15.0 |
| Tesseract | 5.5.0 |
| Tesseract language data | `ara`, `eng`, `osd` |
| pdfplumber | 0.11.11 |
| Pydantic | 2.14.4 |
| python-docx | 1.2.0 |

## Tool Checks

| Check | Command | Result |
|---|---|---|
| Python 3.12 | `.venv-exp/bin/python --version` | Python 3.12.16 |
| Docling import | `.venv-exp/bin/python -c "import docling"` | Passed, Docling 2.154.0 |
| Tesseract version | `tesseract --version` | tesseract 5.5.0 |
| Tesseract languages | `tesseract --list-langs` | `ara`, `eng`, `osd` |
| Arabic font for sample generation | `fc-list \| grep -i Amiri` | Amiri Regular and Bold found |

## Settings Used

| Tool | Settings |
|---|---|
| Docling PDF | `do_ocr=False`, `do_table_structure=True`, `generate_page_images=False` |
| Docling DOCX | Default Docling DOCX converter |
| Tesseract Arabic | `tesseract <image> <output> -l ara --psm 6` |
| Tesseract English | `tesseract <image> <output> -l eng --psm 6` |
| pdfplumber | `extract_text()` and `extract_tables()` per PDF page |

## Peak RAM Method

Peak RAM is the Python process value from `resource.getrusage(RUSAGE_SELF).ru_maxrss`, converted from KiB to MB. For Tesseract, this measures the Python wrapper process only. The Tesseract child process is not included. This limit is recorded next to the Tesseract results.

## Rebuild Commands

```bash
python3 experiments/document_processing/scripts/generate_corpus.py
.venv-exp/bin/python experiments/document_processing/scripts/run_extraction.py --tool docling --input data/corpus/originals/DOC-001_P-101_centrifugal_pump_specification.pdf
.venv-exp/bin/python experiments/document_processing/scripts/run_extraction.py --tool docling --input data/corpus/originals/DOC-002_CH-201_chiller_startup_procedure.docx
.venv-exp/bin/python experiments/document_processing/scripts/run_extraction.py --tool tesseract --language ara --input data/corpus/originals/DOC-003_AR_scanned_pump_page.png
.venv-exp/bin/python experiments/document_processing/scripts/run_extraction.py --tool tesseract --language eng --input data/corpus/originals/DOC-004_C-301_scanned_inspection_sheet.png
.venv-exp/bin/python experiments/document_processing/scripts/run_extraction.py --tool pdfplumber --input data/corpus/originals/DOC-001_P-101_centrifugal_pump_specification.pdf
.venv-exp/bin/python experiments/document_processing/scripts/run_extraction.py --tool pdfplumber --input data/corpus/originals/DOC-007_P-401_mixed_pump_note.pdf
```
