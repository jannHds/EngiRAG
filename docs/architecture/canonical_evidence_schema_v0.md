# Canonical Evidence Schema v0

| Field | Value |
|---|---|
| Owner | Student 2, M2 |
| Version | v0 |
| Contract source | `backend/contracts/schemas.py`, class `EvidenceRecord` |
| ERD source | `docs/architecture/initial_erd.md`, entities `EvidenceUnit`, `EngineeringFact`, `SourceLocation` |
| Reviewer | Student 4 |
| Status | Ready for review. Depends on PR #3 |

## Contract Rule

This schema follows the actual `EvidenceRecord` contract. It does not add new field names. Field details are in `docs/architecture/evidence_field_dictionary.md`.

Examples: `docs/architecture/evidence_examples_v0.json`

Tests: `tests/test_evidence_schema_s1_08.py`

## Evidence Record Shape

| Part | Contract class | Purpose |
|---|---|---|
| Evidence record | `EvidenceRecord` | One traceable unit of extracted content |
| Document reference | `DocumentReference` in `EvidenceRecord.source` | Document, version and access scope |
| Technical facts | `EngineeringFact` list | Equipment, parameter, value and unit links |
| Source locations | `SourceLocation` list | Page, section, table, row, column and cell location |

## Provenance Chain

| Step | Field | Value rule |
|---|---|---|
| 1. Inventory document | Inventory ID, for example `DOC-001` | Kept in the corpus documents. It is mapped to a UUID for the contract |
| 2. Contract document | `source.document_id` (UUID) | One UUID per inventory document. Mapping is in the Field Dictionary |
| 3. Document version | `source.document_version_id` (UUID) | Changes when the source file version changes |
| 4. Content revision | `content_revision_id` (UUID) | Changes when extracted content is corrected. The source version does not change |
| 5. Evidence unit | `evidence_id` (UUID) | Stable inside one content revision |
| 6. Corrected evidence link | `previous_evidence_id` (UUID, optional) | Points to the earlier evidence record when a correction replaces it |

## Inventory ID to UUID Mapping

UUIDs are `uuid5` values with the URL namespace and names such as `EngiRAG/document/DOC-001`.

| Inventory ID | Contract field | UUID |
|---|---|---|
| DOC-001 | `source.document_id` | be100ec3-a830-557b-ac90-52e3ddd14212 |
| DOC-001 Rev. A | `source.document_version_id` | 3e2068f4-a8b2-520e-8b38-d9699e472ea6 |
| DOC-001 revision 1 | `content_revision_id` | 89a4ec40-3872-5634-b6ef-c3f5e5fb2a53 |

## Technical Relationship

```text
Equipment -> Parameter -> Value -> Unit -> Source
P-101     -> Rated flow -> 45.0  -> m3/h -> DOC-001, Table 1, row 1, cells A3:D3
```

| Relationship part | Field |
|---|---|
| Equipment | `EngineeringFact.equipment_identifier` |
| Parameter | `EngineeringFact.parameter_name` |
| Value | `EngineeringFact.value_text`. The value is kept as text so `45.0` is not changed to `45` |
| Unit | `EngineeringFact.unit` |
| Table header path | `EngineeringFact.header_hierarchy`, for example `Operating Data > Parameter / Value / Unit` |
| Fact cells | `EngineeringFact.source_cell_range`, for example `A3:D3` |
| Whole evidence source range | `SourceLocation.cell_range`, for example `A3:F3` |

## Cell Range Rule

| Field | Meaning | Example |
|---|---|---|
| `EngineeringFact.source_cell_range` | Cells that hold this one fact: equipment, parameter, value and unit | `A3:D3` |
| `SourceLocation.cell_range` | Source range of the whole evidence unit | `A3:F3`, the full Table 1 row including the Electrical Data columns |

The two fields are not the same. The fact range is narrower.

## Source Location Rule

| Source type | Required location style | Example |
|---|---|---|
| PDF | `pdf_page_index` and `printed_page_label` when a printed number exists | DOC-001 Table 1: `pdf_page_index` 2, printed page `2` |
| PDF cover or unnumbered page | `pdf_page_index` only | DOC-001 cover: `pdf_page_index` 0 |
| DOCX | `section_reference`, `table_reference`, `row_reference`. No fixed page number | DOC-002: section `3 Operating Limits`, Table 1, data row 1 |
| Scanned page | Page image number in `section_reference` or `row_reference` text, with the OCR output file kept as raw output | DOC-003: page image 1 |

`pdf_page_index` starts at 0. Docling JSON `page_no` starts at 1, so `pdf_page_index = page_no - 1`.

At least one source locator is required by the `SourceLocation` contract.

## Heading and Merged Cell Rule

| Item | Rule |
|---|---|
| Heading path | Stored in `heading_hierarchy` from the largest heading to the smallest heading |
| Multi-level table header | Stored as a flattened path in `header_hierarchy`, for example `Operating Data` then `Parameter` |
| Merged equipment cell | The equipment value may be filled into each row by the extractor. Any repeated text, such as `CH-201 CH-201 CH-201`, must be flagged before approval |
| Raw output | Raw extractor output is never edited. A cleanup creates a new content revision |

## Extraction and Validation Fields

| Field | Rule |
|---|---|
| `extraction_method` | Tool and version as text, for example `Docling 2.154.0` |
| `extraction_confidence` | Number from 0 to 1 only when the tool gives one. `null` when the tool gives none. No value is invented |
| `extraction_issue_location` | Where a problem was found, for example `DOC-002, Table 1, equipment column`. `null` when no issue is recorded |
| `validation_status` | Contract values only: `PENDING`, `NEEDS_REVIEW`, `APPROVED`, `REJECTED` |
| Approved evidence | The contract requires a source location before `APPROVED` |
| Corrections | Raw output is kept. Corrected content goes into a new `content_revision_id`. `previous_evidence_id` links back when a record replaces an older one |

## Scope and Ownership Rule

Scope is stored in `EvidenceRecord.source`.

| Scope | `owner_id` | `conversation_id` | Rule from the contract |
|---|---|---|---|
| `PRIVATE_CONVERSATION` | Required, integer greater than 0 | Required, UUID | Both fields must be present |
| `SHARED` | Must be `null` | Must be `null` | Both fields must be empty |

The schema stores scope and ownership. It does not replace backend authorization checks.

Both S1-08 examples use `SHARED`, so `owner_id` and `conversation_id` are `null`.

## ERD Alignment Done in S1-08

| ERD entity | Field checked | Contract field | Action |
|---|---|---|---|
| `EvidenceUnit` | `extraction_issue_location` | `EvidenceRecord.extraction_issue_location` | Was missing in the ERD field list. Added as `VARCHAR, Nullable` with a rule |
| `EngineeringFact` | `source_cell_range` | `EngineeringFact.source_cell_range` | Was missing in the ERD field list. Added as `VARCHAR, Nullable` with the cell range rule |

No contract field was changed. The rest of `backend/contracts/schemas.py` is unchanged by Student 2.

## Example Records

| Example | Type | Source | Fact check |
|---|---|---|---|
| 1 | `TEXT` paragraph | DOC-001, `pdf_page_index` 1, printed page 1, section `1 Scope` | `P-101`, Rated flow, `45.0`, `m3/h` plus 2 more facts |
| 2 | `TABLE` entry | DOC-001, `pdf_page_index` 2, printed page 2, Table 1, data row 1 | `P-101`, Rated flow, `45.0`, `m3/h`, fact cells `A3:D3`, evidence range `A3:F3` |

Both records use `extraction_confidence: null` and `validation_status: PENDING`.

## Limits

| Limit | Detail |
|---|---|
| Contract dependency | `backend/contracts/schemas.py` is in PR #3. It is not in `develop` yet |
| No database table yet | This is a contract and ERD alignment task. No Django model or migration is added |
| OCR confidence | Tesseract word confidence exists in the TSV output, but no record in v0 maps it to `extraction_confidence`. The field stays `null` |
| DOCX page location | No page field is used for DOCX. Section, table and row are required for citation |
| Validation | Both examples are `PENDING`. Student 4 review is still open |
