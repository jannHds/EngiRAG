# S1-06 — Corpus Manifest and Coverage Matrix

| Field | Value |
|---|---|
| Owner | Student 2 |
| Depends on | S1-05 |
| Reviewer | Student 4 |
| Status | Ready for review |

## Corpus Manifest

| ID | Domain | Type | Pages available | Content type | Tables | Figures | Values | Units | Merged cells | Scan quality | Extraction challenge |
|---|---|---|---:|---|---|---|---|---|---|---|---|
| DOC-001 | Mechanical / pumps | Digital PDF | 3 PDF pages | Headings, paragraphs, Table 1 | Yes | No | Yes | Yes | Yes, multi-level header and merged equipment cell | Not scanned | Keep value linked to equipment, parameter and unit. Separate PDF page order from printed page number |
| DOC-002 | HVAC / chillers | DOCX | No fixed page count | Headings, procedure steps, Table 1 | Yes | No | Yes | Yes | Yes, equipment cell merged across 3 rows | Not scanned | No fixed page number. Use section, table and row. Merged cell text can be repeated |
| DOC-003 | Mechanical / pumps | Scanned page | 1 page image | Arabic inspection lines | No | No | Yes | Yes | No | Good synthetic scan, slight rotation and blur | Arabic OCR errors in identifiers and Latin units |
| DOC-004 | Mechanical / compressors | Scanned page | 1 page image | English inspection lines | No | No | Yes | Yes | No | Good synthetic scan, slight rotation and blur | OCR must keep decimal values and units |
| DOC-005 | Electrical / motors | Digital PDF | 2 PDF pages | Headings, Table 1, Figure 1 | Yes | Yes | Yes | Yes | Yes, equipment cell merged across rows | Not scanned | Figure labels are not normal paragraph text |
| DOC-006 | Mechanical / pumps | DOCX | No fixed page count | Arabic headings, checklist Table 1 | Yes | No | Yes | Yes | Yes, equipment cell merged across 3 rows | Not scanned | Arabic table text with English IDs and units. Use section, table and row |
| DOC-007 | Mechanical / pumps | Mixed PDF | 2 PDF pages | Digital page + scanned image page | No | No | Yes | Yes | No | Page 2 is a clean scanned image | Digital text tools return no text from the scanned page. OCR route is needed |

## Coverage Matrix

| Coverage category | Target | Actual coverage | Document IDs |
|---|---|---|---|
| Digital PDF | At least 1 | 2 | DOC-001, DOC-005 |
| DOCX | At least 1 | 2 | DOC-002, DOC-006 |
| Scanned page | At least 1 where available | 2 | DOC-003, DOC-004 |
| Mixed digital + scanned PDF | Not set in plan | 1 | DOC-007 |
| English document | Included | 5 | DOC-001, DOC-002, DOC-004, DOC-005, DOC-007 |
| Arabic document | Included where available | 2 | DOC-003, DOC-006 |
| Arabic digital PDF | Not set in plan | 0 | None |
| Technical tables | Included | 4 documents | DOC-001, DOC-002, DOC-005, DOC-006 |
| Numerical values and units | Included | 7 documents | DOC-001 to DOC-007 |
| Technical identifiers | Included | 7 documents | DOC-001 to DOC-007 |
| Complex table layout | Included where available | 1 | DOC-001, multi-level header |
| Merged cells | Included where available | 4 documents | DOC-001, DOC-002, DOC-005, DOC-006 |
| Figures | Not set in plan | 1 document | DOC-005, Figure 1 |
| Real manufacturer document | Not set in plan | 0 | None. All samples are synthetic |
| Handwritten page | Not set in plan | 0 | None |
| Low-quality scan | Not set in plan | 0 | None. Both scanned pages are clean synthetic scans |

## Selected Samples for S1-07

| Sample | Document | Exact source location | Reason |
|---|---|---|---|
| Digital PDF | DOC-001 | Whole file. Main check: PDF page index 2, printed page 2, section `3 Technical Data`, Table 1 | Digital text, headings, equipment IDs, values, units, multi-level header and merged cells in one file |
| DOCX | DOC-002 | Section `3 Operating Limits`, Table 1, data rows 1-4 | Heading hierarchy, procedure text, table values and a merged equipment cell. No fixed page number exists |
| OCR page, Arabic | DOC-003 | Page image 1, all 7 lines | Arabic text with English equipment ID `P-101`, decimal values and Latin units |
| OCR page, English | DOC-004 | Page image 1, all 7 lines | English technical terms, decimal values and units on a scanned page |
| Engineering table | DOC-001 | PDF page index 2, printed page 2, Table 1, data row 1: `P-101 / Rated flow / 45.0 / m3/h` | The value is only correct when it stays linked to `P-101`, `Rated flow` and `m3/h` under the `Operating Data` header group |

## Page Reference Rule

| Format | Location rule used |
|---|---|
| PDF | `pdf_page_index` starts at 0. `printed_page_label` is the number printed on the page. DOC-001 PDF page index 1 is printed page 1 because PDF page index 0 is an unnumbered cover |
| DOCX | No fixed page number is used. Section, table and row are used |
| PNG scanned page | Page image 1 is used |

## Coverage Gaps

| Gap | Effect on Sprint 1 | Sprint 2 action |
|---|---|---|
| No real manufacturer document | Results show tool behaviour on controlled samples only | Add one permitted real manual or datasheet |
| No Arabic digital PDF | Arabic PDF text extraction is not tested | Add one permitted Arabic PDF or create one with embedded Arabic text |
| No low-quality or handwritten scan | OCR results are best-case | Add a permitted low-quality scan sample |
| DOCX has no fixed pages | Citation must use section and table location | Keep section/table/row fields in indexing metadata |
