# S1-05 — Document Inventory

| Field | Value |
|---|---|
| Owner | Student 2 |
| Module | M2 — Document Processing & Validation |
| Reviewer | Student 4 |
| Status | Ready for review |
| Access date for all documents | 2026-11-28 |

## Corpus Note

All seven documents are synthetic samples created for EngiRAG Sprint 1 by the project. No confidential document is included. No real equipment must be operated from these values.

Permission basis for every document: created by the EngiRAG project for Sprint 1 experiments. Processing and storage in this repository are permitted.

Generation script: `experiments/document_processing/scripts/generate_corpus.py`

## Inventory

| ID | Title | Original filename | Publisher | Source reference | Version | Language | Format | Sensitivity | Permission status | Storage location |
|---|---|---|---|---|---|---|---|---|---|---|
| DOC-001 | Centrifugal Pump P-101 Specification | DOC-001_P-101_centrifugal_pump_specification.pdf | EngiRAG Sprint 1 synthetic corpus | `experiments/document_processing/scripts/generate_corpus.py` | Rev. A | English | PDF | Public synthetic | Approved for experiments | `data/corpus/originals/DOC-001_P-101_centrifugal_pump_specification.pdf` |
| DOC-002 | Chiller CH-201 Startup Procedure | DOC-002_CH-201_chiller_startup_procedure.docx | EngiRAG Sprint 1 synthetic corpus | `experiments/document_processing/scripts/generate_corpus.py` | Rev. 1 | English | DOCX | Public synthetic | Approved for experiments | `data/corpus/originals/DOC-002_CH-201_chiller_startup_procedure.docx` |
| DOC-003 | سجل فحص المضخة P-101 | DOC-003_AR_scanned_pump_page.png | EngiRAG Sprint 1 synthetic corpus | `experiments/document_processing/scripts/generate_corpus.py` | Rev. A | Arabic + English IDs/units | PNG scanned page | Public synthetic | Approved for experiments | `data/corpus/originals/DOC-003_AR_scanned_pump_page.png` |
| DOC-004 | Compressor C-301 Inspection Sheet | DOC-004_C-301_scanned_inspection_sheet.png | EngiRAG Sprint 1 synthetic corpus | `experiments/document_processing/scripts/generate_corpus.py` | Rev. A | English | PNG scanned page | Public synthetic | Approved for experiments | `data/corpus/originals/DOC-004_C-301_scanned_inspection_sheet.png` |
| DOC-005 | Induction Motor M-204 Datasheet | DOC-005_M-204_motor_datasheet.pdf | EngiRAG Sprint 1 synthetic corpus | `experiments/document_processing/scripts/generate_corpus.py` | Rev. B | English | PDF | Public synthetic | Approved for experiments | `data/corpus/originals/DOC-005_M-204_motor_datasheet.pdf` |
| DOC-006 | قائمة فحص صيانة المضخة P-101 | DOC-006_AR_pump_maintenance_checklist.docx | EngiRAG Sprint 1 synthetic corpus | `experiments/document_processing/scripts/generate_corpus.py` | Rev. A | Arabic + English IDs/units | DOCX | Public synthetic | Approved for experiments | `data/corpus/originals/DOC-006_AR_pump_maintenance_checklist.docx` |
| DOC-007 | Transfer Pump P-401 Mixed Document Note | DOC-007_P-401_mixed_pump_note.pdf | EngiRAG Sprint 1 synthetic corpus | `experiments/document_processing/scripts/generate_corpus.py` | Rev. A | English | Mixed PDF | Public synthetic | Approved for experiments | `data/corpus/originals/DOC-007_P-401_mixed_pump_note.pdf` |

## File Checksums (SHA-256)

| ID | SHA-256 |
|---|---|
| DOC-001 | 48e11fc27209ea75df8dd3ab56227b6fec965c24332cf8564c5b439a9b838ca5 |
| DOC-002 | f68dba76d293fdb41819912881e54ef34ad94ac4837e60ee1e4d3a02a118b842 |
| DOC-003 | 3e002ab4eb5b138f6c8db125c2c00ba1e6df03f45543d5a53630faa26f923891 |
| DOC-004 | 6e8e5104d624dffe4c462fb29b6b67bfc5dc8eccb21a61e9c9e87e0d2173d80b |
| DOC-005 | 7e2f132ca51287456a67098eecd8cb1fdd81ac36f1d19a70603bb0d31e0bb81c |
| DOC-006 | 7eab7b323b81c5709ccf6f2ab4442ea20aa9174e91ec91f68de570bde36ad761 |
| DOC-007 | f7fa247106807c8a6934e1fe75486c72ca92f3a7cd4a95022e61615a8d805778 |

## Storage Rule

| Content | Location |
|---|---|
| Original documents | `data/corpus/originals/` |
| Raw extraction outputs | `experiments/document_processing/outputs/` |
| Experiment scripts | `experiments/document_processing/scripts/` |

## Excluded Documents

| Item | Count |
|---|---:|
| Documents excluded because permission is unresolved | 0 |
| Confidential documents included | 0 |
