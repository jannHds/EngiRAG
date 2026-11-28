# S1-07 — Initial Processing Feasibility Report

| Field | Value |
|---|---|
| Owner | Student 2 |
| Reviewer | Student 4 |
| Status | Ready for review |
| Experiment log | `docs/sprints/sprint-01/student-02/S1-07_extraction_experiment_log.md` |

## Result Summary

| Route | Sample | Result | Use in the next step |
|---|---|---|---|
| Docling on digital PDF | DOC-001 | Pass | Can be used for paragraph and table evidence tests |
| Docling on DOCX | DOC-002 | Needs Review | Text, headings and values can be used. Merged equipment cells need a cleanup check |
| Tesseract on Arabic scanned page | DOC-003 | Needs Review | Numbers were read, but identifiers and units were not safe |
| Tesseract on English scanned page | DOC-004 | Pass | Can be used as a clean English OCR sample |
| pdfplumber on digital PDF | DOC-001 | Pass | Fast fallback for text and table checks. It is not the source of the Docling outputs |
| pdfplumber on mixed PDF | DOC-007 | Needs Review | Digital page worked. Scanned page returned no content |

## What Worked

| Area | Evidence |
|---|---|
| Digital PDF text | EXP-001: all checked paragraphs matched the source |
| Headings in PDF | EXP-001: `1 Scope`, `2 Operating Requirements`, `2.1 Duty Point`, `2.2 Temperature Limits`, `3 Technical Data`, `4 Inspection` kept as headings |
| Headings in DOCX | EXP-002: Title, `1 Purpose`, `2 Pre-Start Checks`, `2.1 Cooling Water`, `2.2 Electrical Supply`, `3 Operating Limits`, `4 Startup Steps` kept |
| Engineering values in digital files | EXP-001 and EXP-002: all checked values and units matched |
| Engineering table in PDF | EXP-001, Table 1: 6 data rows kept their equipment, parameter, value and unit links |
| Source page mapping in PDF | Docling JSON gives `page_no` starting at 1. DOC-001 Table 1: `page_no` 3 → `pdf_page_index` 2 → printed page 2 |
| English OCR | EXP-004: all 7 lines, values and units matched |

## Limits Found

| Limit | Evidence | Risk |
|---|---|---|
| Arabic OCR identifiers are unsafe | EXP-003: `P-101` → `7-101`, `S-101` → `5-101` | Wrong equipment link |
| Arabic OCR with Latin units is unsafe | EXP-003: `bar`, `degC`, `m3/h` not read correctly | Value can be linked to a wrong or missing unit |
| DOCX merged cells can repeat text | EXP-002: `CH-201 CH-201 CH-201` in one cell | Repeated equipment text in chunks |
| DOCX has no page location | EXP-002 Docling JSON has no page data | Citation must use section, table and row |
| Mixed PDF pages are not detected by a text-only route | EXP-006: no content from the scanned page | Missing evidence if OCR is not added |
| Docling PDF run is heavy for this machine | EXP-001: 39.881 s, peak RAM 1375.6 MB on a 1.9 GiB machine | Large files need page limits or a stronger machine |
| OCR gives no heading structure | EXP-003 and EXP-004 title lines are plain text | Heading hierarchy must be added by a later step or left empty |

## Feasibility Decision

| Question | Answer |
|---|---|
| Can Docling extract usable evidence from a digital PDF? | Yes, for DOC-001. Status: Pass |
| Can Docling extract usable evidence from a DOCX? | Yes, with a merged-cell check. Status: Needs Review |
| Can Tesseract read the English scanned page? | Yes, for the clean synthetic page DOC-004. Status: Pass |
| Can Tesseract read the Arabic scanned page? | Partly. Numbers matched, identifiers and units failed. Status: Needs Review |
| Can one text-only route handle mixed PDFs? | No. DOC-007 page index 1 needs OCR |
| Is an accuracy percentage reported? | No. No ground truth file was built. Only manual item checks are reported |

## RAG Sample for Student 1

| Field | Value |
|---|---|
| File | `experiments/document_processing/outputs/rag_sample_for_student1.json` |
| Document | DOC-001 |
| Text source | Docling output, section `1 Scope` |
| Source location | `pdf_page_index` 1, printed page 1, section `1 Scope` |
| Validation status | `PENDING` |
| Extraction confidence | `null`. Docling gave no confidence value for this record |

## Sprint 2 Priorities from S1-07

| Priority | Reason |
|---|---|
| Add a page-type check for mixed PDFs, then route image pages to OCR | F-05 |
| Test Arabic OCR settings and a second OCR route for Arabic IDs and units | F-02, F-03, F-04 |
| Add a merged-cell cleanup and check step for DOCX tables | F-01 |
| Keep DOCX citation on section, table and row | F-06 |
| Set page or file-size limits for Docling runs on small machines | EXP-001 RAM result |
