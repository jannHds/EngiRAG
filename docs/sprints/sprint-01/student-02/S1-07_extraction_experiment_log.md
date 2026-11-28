# S1-07 — Extraction Experiment Log

| Field | Value |
|---|---|
| Owner | Student 2 |
| Depends on | S1-05, S1-06, S1-02 |
| Reviewer | Student 4 |
| Status | Ready for review |
| Environment record | `experiments/document_processing/configs/environment.md` |

## Experiments

| Experiment ID | Document ID | Type | Tool and version | Settings | Source location | Runtime (s) | Peak RAM (MB) | Raw output | Status |
|---|---|---|---|---|---|---:|---:|---|---|
| EXP-001 | DOC-001 | Digital PDF | Docling 2.154.0 | OCR off, table structure on | Whole file, 3 PDF pages | 39.881 | 1375.6 | `experiments/document_processing/outputs/DOC-001_P-101_centrifugal_pump_specification.docling.md` | Pass |
| EXP-002 | DOC-002 | DOCX | Docling 2.154.0 | Default DOCX converter | Whole file, sections 1-4, Table 1 | 4.451 | 675.5 | `experiments/document_processing/outputs/DOC-002_CH-201_chiller_startup_procedure.docling.md` | Needs Review |
| EXP-003 | DOC-003 | Scanned page | Tesseract 5.5.0 | `-l ara --psm 6` | Page image 1, 7 lines | 1.080 | 14.4, wrapper only | `experiments/document_processing/outputs/DOC-003_AR_scanned_pump_page.tesseract.txt` | Needs Review |
| EXP-004 | DOC-004 | Scanned page | Tesseract 5.5.0 | `-l eng --psm 6` | Page image 1, 7 lines | 1.184 | 14.3, wrapper only | `experiments/document_processing/outputs/DOC-004_C-301_scanned_inspection_sheet.tesseract.txt` | Pass |
| EXP-005 | DOC-001 | Digital PDF | pdfplumber 0.11.11 | Text and table extraction per page | Whole file, 3 PDF pages | 0.306 | 38.2 | `experiments/document_processing/outputs/DOC-001_P-101_centrifugal_pump_specification.pdfplumber.txt` | Pass |
| EXP-006 | DOC-007 | Mixed PDF | pdfplumber 0.11.11 | Text and table extraction per page | PDF page index 0 and 1 | 0.080 | 34.5 | `experiments/document_processing/outputs/DOC-007_P-401_mixed_pump_note.pdfplumber.txt` | Needs Review |

## Manual Checks

| Experiment ID | Text | Headings | Equipment IDs | Numbers and decimals | Units | Table relationships | Source location |
|---|---|---|---|---|---|---|---|
| EXP-001 | Match | Match | Match: `P-101`, `M-101`, `S-101`, `B-101` | Match: `45.0`, `32.5`, `10.0`, `80.0`, `75.5`, `2900`, `7.5`, `4.5` | Match | Match. See Table Check below | Match. Docling page 3 = `pdf_page_index` 2 = printed page 2 |
| EXP-002 | Match | Match | Match in text: `CH-201`, `P-201`, `M-201`, `XV-201` | Match: `120.0`, `7.0`, `12.5`, `21.5`, `400` | Match | Not full match. Merged equipment cell was repeated 3 times in one cell | No page data. Section and table location only |
| EXP-003 | Partial match | No heading structure from OCR | Errors: `P-101` read as `7-101`, `S-101` read as `5-101`, `DOC-003` read as `100-003` | Match: `9.8`, `61.5`, `44.6` | Errors: `bar`, `degC` and `m3/h` were not read correctly | No table in source | Page image 1 only |
| EXP-004 | Match | Title line read as plain text | Match: `C-301`, `DOC-004` | Match: `12.4`, `88.0`, `3.2`, `5.1` | Match: `bar`, `degC`, `mm/s` | No table in source | Page image 1 only |
| EXP-005 | Match | Headings read as plain lines | Match | Match | Match | Table grid kept. Merged equipment cell appears after the first data row in plain text order | PDF page index printed in the output file |
| EXP-006 | Page index 0 match. Page index 1 scanned content missing | Headings read as plain lines | `P-401` match on page index 0 | `12.0` and `18.0` match on page index 0 | `m3/h` and `m` match on page index 0 | No table in source | PDF page index printed in the output file |

## Table Check — DOC-001, Table 1

Source location: PDF page index 2, printed page 2, section `3 Technical Data`, Table 1.

| Source item | Source value | Docling output | Result |
|---|---|---|---|
| Header group | `Operating Data` over Parameter, Value, Unit | `Operating Data - Parameter`, `Operating Data - Value`, `Operating Data - Unit` | Match, flattened |
| Header group | `Electrical Data` over Value, Unit | `Electrical Data - Value`, `Electrical Data - Unit` | Match, flattened |
| Data row 1 | `P-101`, Rated flow, `45.0`, `m3/h` | `P-101`, Rated flow, `45.0`, `m3/h` | Match |
| Data row 2 | `P-101` merged cell, Rated head, `32.5`, `m` | `P-101`, Rated head, `32.5`, `m` | Match. Merged cell value was filled into both rows |
| Data row 3 | `P-101 / M-101`, Rated speed, `2900`, `rpm` | Same | Match |
| Data row 4 | `P-101 / M-101`, Motor rated power, `7.5`, `kW` under Electrical Data | Same | Match |
| Data row 5 | `P-101`, Maximum casing pressure, `10.0`, `bar` | Same | Match |
| Data row 6 | `P-101`, Trip temperature, `80.0`, `degC` | Same | Match |
| Cell range for data row 1 fact | Equipment, parameter, value and unit cells `A3:D3` | Row kept in table output | Recorded as `EngineeringFact.source_cell_range = A3:D3` in the S1-08 example |
| Cell range for the whole evidence row | Full table row `A3:F3` | Row kept in table output | Recorded as `SourceLocation.cell_range = A3:F3` in the S1-08 example |

## DOCX Table Check — DOC-002, Table 1

Source location: section `3 Operating Limits`, Table 1.

| Source item | Source value | Docling output | Result |
|---|---|---|---|
| Data rows 1-3 equipment | `CH-201` in one merged cell | `CH-201 CH-201 CH-201` in each of the 3 rows | Needs Review. Value is correct but the merged cell text is repeated |
| Data row 1 | Rated cooling capacity, `120.0`, `kW` | Same | Match |
| Data row 2 | Chilled-water supply setpoint, `7.0`, `degC` | Same | Match |
| Data row 3 | Chilled-water return limit, `12.5`, `degC` | Same | Match |
| Data row 4 | `P-201`, Rated flow, `21.5`, `m3/h` | Same | Match |

## OCR Check — DOC-003, Arabic Page

Source location: page image 1.

| Source text | Tesseract output | Error type |
|---|---|---|
| سجل فحص المضخة P-101 | جل خص المضخة 7-101 | OCR Character Error, Technical Identifier Error |
| معرّف الوثيقة: DOC-003 | معرف الوثيقة: 100-003 | Technical Identifier Error |
| ضغط التشغيل المقاس: 9.8 bar | ضغط التشغيل المقاس: 9.8 with incorrect unit text | Incorrect Unit |
| درجة الحرارة المقاسة: 61.5 degC | درجة الحرارة المقاسة: 61.5 with incorrect unit text | Incorrect Unit |
| معدل التدفق المقاس: 44.6 m3/h | معدل التدفق المقاس: 44.6 1723/1 | Incorrect Unit |
| حالة الختم S-101: لا يوجد تسرب ظاهر | حالة احتم 5-101: لا يوجد تسرب ظاهر | OCR Character Error, Technical Identifier Error |
| All 3 decimal values: `9.8`, `61.5`, `44.6` | Same 3 values | Match |

## OCR Check — DOC-004, English Page

Source location: page image 1.

| Check | Result |
|---|---|
| All 7 lines | Match |
| Equipment ID `C-301` | Match |
| Values `12.4`, `88.0`, `3.2`, `5.1` | Match |
| Units `bar`, `degC`, `mm/s` | Match |
| Heading structure | Not provided. Title is plain OCR text |

## Failure Log

| ID | Experiment | Failure type | Detail | Effect |
|---|---|---|---|---|
| F-01 | EXP-002 | Table Structure Loss | Merged `CH-201` cell text repeated 3 times in one output cell | Equipment name needs a cleanup rule before indexing |
| F-02 | EXP-003 | OCR Character Error | Arabic words and the seal word were read with wrong characters | Arabic paragraph evidence cannot be approved from raw OCR |
| F-03 | EXP-003 | Technical Identifier Error | `P-101` → `7-101`, `S-101` → `5-101`, `DOC-003` → `100-003` | Citation and equipment linking would fail |
| F-04 | EXP-003 | Incorrect Unit | `bar`, `degC`, `m3/h` not read correctly next to Arabic text | Value-unit links are unsafe in this output |
| F-05 | EXP-006 | Missing Text | pdfplumber returned no scanned-page content for DOC-007 PDF page index 1 | Mixed PDFs need a page-type check and an OCR route |
| F-06 | EXP-002 | Missing Page Reference | Docling DOCX output has no page data | DOCX evidence must use section, table and row |
| F-07 | EXP-001 | Heading Structure Loss | None observed. Multi-level table header was flattened into combined header names | Header group is kept, but as text, not as a two-row header |

## Accuracy Percentages

No accuracy percentage is reported. Checks were manual source-to-output comparisons of the listed items. No full-document ground truth file was built in Sprint 1.
