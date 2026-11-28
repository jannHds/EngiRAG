# Student 2 — Sprint 1 Final Review and Handover

| Field | Value |
|---|---|
| Owner | Student 2, Alzahraa, M2 |
| Tasks | S1-05, S1-06, S1-07, S1-08 |
| Reviewer | Student 4, Lujain (`lujain66663-dev`) |
| Branch | `feature/S1-05-S1-08-student-02-m2` |
| Base | `develop`, with S1-03 contract compatibility checked against `feature/S1-03-database-contracts` (PR #3) |
| Status | Ready for review. Not merged |

## Acceptance Check

| Task | Criterion | Result | Evidence |
|---|---|---|---|
| S1-05 | 5-10 documents with unique IDs | Done. 7 documents, DOC-001 to DOC-007 | `docs/sprints/sprint-01/student-02/S1-05_document_inventory.md` |
| S1-05 | Source, format, language, version, permission and sensitivity recorded | Done | Same inventory file, one row per document |
| S1-05 | No unauthorized confidential document | Done. All samples are synthetic and project-owned | Inventory corpus note |
| S1-05 | Originals separated from outputs | Done | `data/corpus/originals/` and `experiments/document_processing/outputs/` |
| S1-06 | Manifest fields for every document | Done | `docs/sprints/sprint-01/student-02/S1-06_corpus_manifest_and_coverage.md` |
| S1-06 | Coverage matrix with actual values | Done. Missing categories recorded as 0 | Same file, Coverage Matrix |
| S1-06 | Digital PDF, DOCX, OCR page and engineering table selected with exact locations | Done | Same file, Selected Samples for S1-07 |
| S1-07 | Python 3.12 environment and tool versions recorded | Done. Python 3.12.16, Docling 2.154.0, Tesseract 5.5.0, `eng` and `ara` found | `experiments/document_processing/configs/environment.md` |
| S1-07 | Docling run on a digital PDF and a DOCX | Done. EXP-001 and EXP-002 | `docs/sprints/sprint-01/student-02/S1-07_extraction_experiment_log.md` |
| S1-07 | Tesseract run on a permitted scanned page with the correct language | Done. EXP-003 Arabic, EXP-004 English | Same log, OCR Check tables |
| S1-07 | Values, units, IDs and table relationships checked against the source | Done | Same log, Manual Checks and Table Check tables |
| S1-07 | Errors classified, runtime and RAM recorded | Done. F-01 to F-07 | Same log, Failure Log |
| S1-07 | No unmeasured accuracy percentage | Done. No percentage is reported | Same log, Accuracy Percentages |
| S1-07 | RAG sample for Student 1 | Done | `experiments/document_processing/outputs/rag_sample_for_student1.json` |
| S1-08 | Schema follows the actual `EvidenceRecord` | Done | `docs/architecture/canonical_evidence_schema_v0.md` |
| S1-08 | Field dictionary | Done | `docs/architecture/evidence_field_dictionary.md` |
| S1-08 | `extraction_issue_location` in `EvidenceUnit` ERD list | Done. Added as optional. Contract already had it | `docs/architecture/initial_erd.md`, entity 8 |
| S1-08 | `source_cell_range` in `EngineeringFact` ERD list | Done. Added as optional. Contract already had it | `docs/architecture/initial_erd.md`, entity 9 |
| S1-08 | Two example records, one paragraph and one table entry | Done | `docs/architecture/evidence_examples_v0.json` |
| S1-08 | Examples pass the Pydantic contract and survive save/read | Done. Tested | `tests/test_evidence_schema_s1_08.py` |
| S1-08 | `extraction_confidence` is `null` when the tool gives none | Done in both examples | Example file and test `test_missing_tool_confidence_stays_null` |
| S1-08 | Scope and ownership rules recorded | Done | Schema file, Scope and Ownership Rule |
| All | Student 4 peer review | Pending. Review requested on the pull request from `lujain66663-dev` | Pull request for this branch |
| All | Merge | Not done. Left to the team | This file |

## Test Results

| Test run | Command | Result |
|---|---|---|
| Evidence and contract tests | `.venv-exp/bin/python -m pytest tests/test_evidence_schema_s1_08.py tests/test_contracts.py -q` | 23 passed |
| Full test suite | `.venv-exp/bin/python -m pytest tests/ -q -o DJANGO_SETTINGS_MODULE=config.settings_test` with test environment values | 24 passed |

## Handover

| To | GitHub account | What they receive | Path |
|---|---|---|---|
| Student 1, Jana, Sprint Leader and M1 | `jannHds` | RAG sample with text, source location and chunking metadata. Corpus inventory | `experiments/document_processing/outputs/rag_sample_for_student1.json`, `docs/sprints/sprint-01/student-02/S1-05_document_inventory.md` |
| Student 3, Leen, M3/M4 indexing and retrieval | `lunaa224-6` | Corpus manifest, coverage, evidence examples and heading/table metadata rules | `docs/sprints/sprint-01/student-02/S1-06_corpus_manifest_and_coverage.md`, `docs/architecture/evidence_examples_v0.json` |
| Student 4, Lujain, M5 validation and citations | `lujain66663-dev` | Evidence schema, field dictionary, examples, source locations, pending validation status. Reviewer of this work | `docs/architecture/canonical_evidence_schema_v0.md`, `docs/architecture/evidence_field_dictionary.md` |
| Student 5, Asma, M6 access and security | `Asma272` | Scope rule: `PRIVATE_CONVERSATION` needs owner and conversation, `SHARED` needs both empty. Schema stores scope, backend checks stay in the backend | `docs/architecture/canonical_evidence_schema_v0.md`, Scope and Ownership Rule |

## Actual Constraints

| Constraint | Detail |
|---|---|
| PR #3 is still open | `backend/contracts/schemas.py` and `docs/architecture/initial_erd.md` are not in `develop`. This branch was checked against `feature/S1-03-database-contracts`. The pull request for this branch must be merged after, or together with, PR #3 |
| Corpus is synthetic only | No real manufacturer document, no Arabic digital PDF, no low-quality or handwritten scan. Coverage values are recorded in S1-06 |
| Machine limit | 2 CPU and 1.9 GiB RAM. Docling on DOC-001 used 1375.6 MB peak |
| Arabic OCR | Identifiers and Latin units failed on DOC-003. Raw Arabic OCR cannot be approved as evidence |
| DOCX location | No fixed page number. Section, table and row must be used |
| Tesseract RAM value | Peak RAM for Tesseract rows measures the Python wrapper only |
| Review status | Student 4 review is pending. Both evidence examples stay `PENDING` |

## Sprint 2 Priorities

| Priority | Source |
|---|---|
| Route image pages in mixed PDFs to OCR after a page-type check | F-05 |
| Improve Arabic OCR for equipment IDs and Latin units, then retest DOC-003 | F-02, F-03, F-04 |
| Add a merged-cell cleanup check for DOCX tables | F-01 |
| Add one permitted real manufacturer document and one Arabic digital PDF | S1-06 coverage gaps |
| Build a small ground truth set before any accuracy percentage is reported | S1-07 manual check limit |
| Decide how Tesseract word confidence maps to `extraction_confidence`, or keep it `null` | S1-08 limits |
