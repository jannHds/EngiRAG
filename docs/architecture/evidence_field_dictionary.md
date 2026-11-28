# Evidence Field Dictionary

| Field | Value |
|---|---|
| Schema | Canonical Evidence Schema v0 |
| Contract | `backend/contracts/schemas.py` |
| Examples | `docs/architecture/evidence_examples_v0.json` |

## EvidenceRecord

| Field | Type | Required | Meaning | Example |
|---|---|---|---|---|
| `evidence_id` | UUID | Yes | Unique ID of this evidence record. Stable inside one content revision | 8d7d6d5c-7a84-582e-b135-ed827d20278d |
| `source` | `DocumentReference` | Yes | Document, version and scope. See the next table | See example file |
| `content_revision_id` | UUID | Yes | Revision of the extracted content. A correction creates a new revision | 89a4ec40-3872-5634-b6ef-c3f5e5fb2a53 |
| `content` | Text, min length 1 | Yes | Extracted text or one table entry as text | `P-101 \| Rated flow \| 45.0 \| m3/h` |
| `page_number` | Integer ≥ 1 or null | No | Legacy page field kept by the contract. `SourceLocation` is the main location record | 3 |
| `section_reference` | Text or null | No | Legacy section field kept by the contract | `3 Technical Data` |
| `evidence_type` | `TEXT`, `TABLE`, `FIGURE`, `OTHER` | No, default `TEXT` | Type of evidence unit | `TABLE` |
| `language` | Text or null | No | Content language code | `en` |
| `heading_hierarchy` | List of text | No, default empty | Heading path, largest to smallest | `Centrifugal Pump P-101 Specification` → `3 Technical Data` |
| `engineering_facts` | List of `EngineeringFact` | No, default empty | Structured equipment, parameter, value and unit facts | See example file |
| `source_locations` | List of `SourceLocation` | No, default empty | Source locations. Required in practice before approval | See example file |
| `extraction_method` | Text or null | No | Tool and version that produced the raw output | `Docling 2.154.0` |
| `extraction_confidence` | Number 0 to 1 or null | No | Tool confidence only when the tool provides it. `null` means not provided | `null` |
| `extraction_issue_location` | Text or null | No | Location of a known extraction problem. `null` means no issue recorded | `DOC-002, Table 1, equipment column` |
| `validation_status` | `PENDING`, `NEEDS_REVIEW`, `APPROVED`, `REJECTED` | No, default `PENDING` | Human validation state | `PENDING` |
| `previous_evidence_id` | UUID or null | No | Earlier record that this record replaces after a correction | `null` |

## DocumentReference — `EvidenceRecord.source`

| Field | Type | Required | Meaning | Example |
|---|---|---|---|---|
| `document_id` | UUID | Yes | Contract ID of the document. Mapped from the inventory ID | DOC-001 → be100ec3-a830-557b-ac90-52e3ddd14212 |
| `document_version_id` | UUID | Yes | Contract ID of the source version | DOC-001 Rev. A → 3e2068f4-a8b2-520e-8b38-d9699e472ea6 |
| `visibility_scope` | `PRIVATE_CONVERSATION` or `SHARED` | Yes | Access scope of the source document | `SHARED` |
| `owner_id` | Integer > 0 or null | No | Owning user. Required for `PRIVATE_CONVERSATION`. Must be `null` for `SHARED` | `null` |
| `conversation_id` | UUID or null | No | Conversation that owns a private document. Required for `PRIVATE_CONVERSATION`. Must be `null` for `SHARED` | `null` |

## EngineeringFact

| Field | Type | Required | Meaning | Example |
|---|---|---|---|---|
| `equipment_identifier` | Text or null | No | Equipment name or tag | `P-101` |
| `parameter_name` | Text, min length 1 | Yes | Technical parameter | `Rated flow` |
| `value_text` | Text, min length 1 | Yes | Value kept as written in the source. Decimal text is not reformatted | `45.0` |
| `unit` | Text or null | No | Measurement unit as written in the source | `m3/h` |
| `header_hierarchy` | List of text | No, default empty | Table header path for this fact | `Operating Data` → `Value` |
| `source_cell_range` | Text or null | No | Cells that hold this fact: equipment, parameter, value and unit. Narrower than `SourceLocation.cell_range` | `A3:D3` |

## SourceLocation

| Field | Type | Required | Meaning | Example |
|---|---|---|---|---|
| `pdf_page_index` | Integer ≥ 0 or null | No | Page order inside the PDF file. Starts at 0 | 2 |
| `printed_page_label` | Text or null | No | Page number printed on the page. Not the same as `pdf_page_index` | `2` |
| `section_reference` | Text or null | No | Section or heading reference | `3 Technical Data` |
| `table_reference` | Text or null | No | Table name or number | `Table 1 - P-101 operating data` |
| `row_reference` | Text or null | No | Row inside the table | `Data row 1 (Rated flow)` |
| `column_reference` | Text or null | No | Column or column group | `Operating Data: Parameter / Value / Unit` |
| `cell_range` | Text or null | No | Source range of the whole evidence unit | `A3:F3` |
| `heading_hierarchy` | List of text | No, default empty | Heading path at this location | `3 Technical Data` → `Table 1 - P-101 operating data` |

At least one of `pdf_page_index`, `printed_page_label`, `section_reference`, `table_reference` or `cell_range` must be present.

## Enum Values Used As-Is

| Enum | Values |
|---|---|
| `VisibilityScope` | `PRIVATE_CONVERSATION`, `SHARED` |
| `ValidationStatus` | `PENDING`, `NEEDS_REVIEW`, `APPROVED`, `REJECTED` |
| `EvidenceType` | `TEXT`, `TABLE`, `FIGURE`, `OTHER` |

## Inventory ID Mapping Rule

| Inventory item | Contract name used for `uuid5` | Field |
|---|---|---|
| DOC-001 | `EngiRAG/document/DOC-001` | `source.document_id` |
| DOC-001 Rev. A | `EngiRAG/document/DOC-001/version/Rev.A` | `source.document_version_id` |
| DOC-001 revision 1 | `EngiRAG/document/DOC-001/content-revision/1` | `content_revision_id` |
