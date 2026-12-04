# Document Processing Experiments — Sprint 1

| Part | Path |
|---|---|
| Corpus generation script | `scripts/generate_corpus.py` |
| Extraction runner | `scripts/run_extraction.py` |
| Environment record | `configs/environment.md` |
| Raw outputs | `outputs/` |
| Original documents | `data/corpus/originals/` |

## Run

```bash
.venv-exp/bin/python experiments/document_processing/scripts/generate_corpus.py
.venv-exp/bin/python experiments/document_processing/scripts/run_extraction.py --tool docling --input data/corpus/originals/DOC-001_P-101_centrifugal_pump_specification.pdf
.venv-exp/bin/python experiments/document_processing/scripts/run_extraction.py --tool docling --input data/corpus/originals/DOC-002_CH-201_chiller_startup_procedure.docx
.venv-exp/bin/python experiments/document_processing/scripts/run_extraction.py --tool tesseract --language ara --input data/corpus/originals/DOC-003_AR_scanned_pump_page.png
.venv-exp/bin/python experiments/document_processing/scripts/run_extraction.py --tool tesseract --language eng --input data/corpus/originals/DOC-004_C-301_scanned_inspection_sheet.png
```

The extraction runner prints one JSON line per run with runtime, peak RAM and output files.
