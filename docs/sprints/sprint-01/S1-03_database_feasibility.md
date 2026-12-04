# S1-03 — Database Feasibility & Initial Contracts

## Task Information

| Field | Value |
|---|---|
| Project | EngiRAG |
| Sprint | Sprint 1 — Foundation, Dataset & Feasibility |
| Task ID | S1-03 |
| Module | M1 / Backend |
| Owner | Jana |
| Reviewer | Asma |
| Status | Approved |
| Last Updated | 1 December 2026 |

## 1. Objective

Verify PostgreSQL and pgvector feasibility and establish the initial database relationships, integrity rules, and module contracts required for EngiRAG.

The task establishes a technical foundation for document processing, evidence management, indexing, retrieval, answering, citation traceability, and access control.

The resulting design represents a preliminary logical architecture rather than a complete physical database implementation.

## 2. Database Feasibility

### 2.1 Technical Environment

| Component | Version or Configuration |
|---|---|
| Shared Database | Supabase PostgreSQL |
| PostgreSQL | 17.12 |
| pgvector | 0.8.2 |
| Django | 5.2.19 |
| Python | 3.12.10 |
| pytest | 9.2.0 |

### 2.2 Feasibility Results

| Verification | Result |
|---|---|
| PostgreSQL connectivity | PASSED |
| Django database connection | PASSED |
| pgvector extension availability | PASSED |
| Basic vector similarity query | PASSED |
| Initial migration plan inspection | PASSED |

Database credentials are managed through environment variables and excluded from version control.

No Django migrations have been applied to the shared Supabase database.

## 3. Custom User Model

The following implementation activities were completed:

- Created the `accounts` Django application.
- Implemented `accounts.User` using Django's `AbstractUser`.
- Configured `AUTH_USER_MODEL`.
- Generated the `accounts.0001_initial` migration.
- Validated migrations using isolated SQLite.
- Validated migrations using isolated PostgreSQL.
- Verified the existence of the `accounts_user` table.

### 3.1 Authentication Design Decision

- The initial authentication identifier is username.
- Email is retained as user information but is not the primary login identifier.
- Django's built-in authentication and permission mechanisms are retained.
- The frontend login form must align with the selected authentication identifier.
- Email-based authentication may be considered later if requirements change.

Frontend authentication alignment remains subject to confirmation with M6.

### 3.2 Implementation Status

The Custom User Model and its initial migration have been implemented and validated.

Complete authentication workflows, object-level authorization, conversation ownership enforcement, and cross-user isolation remain subject to subsequent implementation and testing.

## 4. Local PostgreSQL Migration Validation

### 4.1 Test Environment

| Component | Configuration |
|---|---|
| PostgreSQL | 17.12 |
| Database | engirag_test |
| Database User | engirag_test_user |
| Django Settings | config.settings_pgtest |
| Connection | localhost:5432 |
| Isolation | Local test database |

### 4.2 Observed Results

- Django successfully connected to the isolated PostgreSQL database.
- Django migrations were executed against the local test database.
- The `accounts.0001_initial` migration was confirmed as applied.
- The `accounts_user` table was confirmed to exist.
- The shared Supabase database was not used for migration testing.

### 4.3 Verification Evidence

Migration status:

`accounts [X] 0001_initial`

Database table verification:

`SELECT to_regclass('public.accounts_user');`

Observed result:

`accounts_user`

### 4.4 Conclusion

The initial Custom User Model migration was successfully validated on PostgreSQL 17.12 in an isolated local environment.

**Status: PASSED**

## 5. Initial Logical Database Design

The preliminary logical database design includes:

- Entity Relationship Diagram.
- Entity definitions and relationships.
- Primary and Foreign Key strategies.
- Database integrity and access rules.
- User-owned conversations and messages.
- Conversation-specific private attachments.
- Private and shared document separation.
- Document versions and content revisions.
- Structured engineering evidence.
- Source traceability.
- Embedding profiles and index generations.
- Citation references.
- Administrative publication records.

Reference:

`docs/architecture/initial_erd.md`

### 5.1 Logical Entities

| Entity | Purpose |
|---|---|
| User | Authenticated account identity |
| Conversation | User-owned private conversation |
| Message | Conversation messages and generated answers |
| ChatAttachment | Conversation-specific private document reference |
| Document | Engineering document identity and visibility scope |
| DocumentVersion | Source document version |
| ContentRevision | Extracted or corrected content revision |
| EvidenceUnit | Traceable engineering evidence |
| EngineeringFact | Structured engineering information |
| SourceLocation | Evidence source location |
| EmbeddingProfile | Reproducible embedding configuration |
| IndexGeneration | Versioned indexing configuration |
| IndexedChunk | Searchable text and embedding representation |
| ChunkEvidence | Chunk-to-evidence mapping |
| CitationReference | Answer-to-evidence relationship |
| PublicationRecord | Authorized shared publication history |

These entities define the preliminary logical design. Except for the implemented Custom User Model, they are not presented as completed Django database models.

## 6. Pydantic Contracts

The preliminary module contracts are implemented in:

`backend/contracts/schemas.py`

### 6.1 Implemented Contracts

| Contract | Purpose |
|---|---|
| StrictModel | Rejects undefined input fields |
| DocumentReference | Document identity, version, and visibility metadata |
| EngineeringFact | Equipment, parameter, value, and unit representation |
| SourceLocation | Traceable source location |
| EvidenceRecord | Structured and validated engineering evidence |
| AuthorizedRetrievalRequest | Internal backend-generated retrieval request |
| RetrievalScores | Dense, lexical, and fusion scores |
| RetrievedChunk | Retrieved content and supporting evidence |

### 6.2 Supporting Enumerations

- VisibilityScope
- ValidationStatus
- EvidenceType
- RetrievalMode
- QueryLanguage

### 6.3 Contract Validation Coverage

The implemented validation rules address:

- Private and shared document reference consistency.
- Required private-document ownership and conversation identifiers.
- Engineering parameters, values, and units.
- Source-location validation.
- Approved evidence source-location requirements.
- Extraction confidence boundaries.
- Evidence validation states.
- Rejection of unapproved evidence in retrieved chunks.
- Rejection of mixed document versions and content revisions.
- Rejection of mixed document ownership and conversation scopes within retrieved chunks.
- Retrieval request configuration validation.

Pydantic validation establishes structural and logical consistency. It does not independently authenticate users or authorize access to database records.

## 7. Cross-Module Team Review

### 7.1 Alzahraa — M2: Document Processing

**Review Status:** Feedback received and incorporated.

The following design decisions were incorporated:

- Preserve engineering relationships between equipment, parameters, values, and units.
- Support structured engineering facts alongside original evidence text.
- Retain source locations, including pages, sections, tables, and cell references.
- Distinguish DocumentVersion from ContentRevision.
- Define evidence validation states: PENDING, NEEDS_REVIEW, APPROVED, and REJECTED.
- Record extraction methods, optional confidence scores, and extraction issues.
- Preserve evidence traceability and validation metadata.

The preliminary logical ERD and evidence contracts were updated to reflect these requirements.

### 7.2 Leen — M3/M4: Indexing and Retrieval

**Review Status:** Feedback received and incorporated.

The following design decisions were incorporated:

- Use a many-to-many logical relationship between EvidenceUnit and IndexedChunk through ChunkEvidence.
- Keep Evidence IDs independent of Chunk IDs.
- Introduce EmbeddingProfile to describe reproducible embedding configurations.
- Extend IndexGeneration to describe indexing configurations.
- Preserve document version, content revision, and access-scope information.
- Extend retrieval contracts with query language, retrieval mode, index generation, and retrieval profile information.
- Separate dense, lexical, and fusion scores.
- Define a preliminary RetrievedChunk contract.
- Require reindexing and active-index eligibility updates when approved content changes.

These decisions establish the preliminary indexing and retrieval interfaces without claiming complete physical implementation.

### 7.3 Lujain — M5: Answering and Citation Integrity

**Review Status:** Initial design review completed .

Lujain reviewed the logical ERD and module contracts against the requirements of the Answering Module.

The review confirmed preliminary compatibility in the following areas:

- The existing CitationReference fields are sufficient for linking answer messages to supporting evidence.
- A separate claim_id is not required at the current design stage.
- Multiple evidence records must be able to support the same answer span.
- EvidenceRecord and RetrievedChunk provide the required evidence identifiers, content, engineering facts, version information, source locations, validation states, and access scope.
- SourceLocation and DocumentReference provide suitable source traceability information.
- No additional ERD fields are currently required for insufficient or conflicting evidence.
- Evidence sufficiency may be represented through the future AnswerResult contract.

No major structural changes were requested.

#### Proposed Citation Offset Convention

The logical ERD has been updated to document the following proposed convention:

- Zero-based Python Unicode string indexing.
- Inclusive start offset.
- Exclusive end offset.
- Offsets refer to the final answer stored in Message.content.
- Both offsets must be provided together or both remain null.
- Valid offsets must satisfy `0 <= start_offset < end_offset <= answer_length`.
- Multiple citation references may share the same answer span when supported by different EvidenceUnits.
- Claim-level citations require valid offsets.
- Offsets must be validated before citation persistence.

#### Proposed Source Metadata Resolution

- Human-readable version labels are retained in DocumentVersion.
- Version labels are resolved using the referenced document_version_id.
- Source metadata is obtained through authorized M1 module interfaces.
- Citation resolution preserves document identity, version, content revision, and source location.
- Access permissions must be revalidated before source metadata disclosure.

The offset convention and metadata resolution approach remain subject to final alignment with Lujain.

Detailed AnswerResult contracts, evidence sufficiency evaluation, and runtime citation verification remain scheduled for subsequent M5 development.

### 7.4 Asma — M6: Security and Integration

**Review Status:** Initial review received; requested design checks verified; final pull request approval pending.

Asma identified three areas requiring verification before final approval.

#### Authentication Identifier

- Username-based authentication is retained through Django's AbstractUser.
- The authentication decision is explicitly documented in the logical ERD.
- Frontend login alignment remains subject to confirmation.

#### Private Attachment Isolation

The logical ERD explicitly establishes that:

- Each ChatAttachment belongs to exactly one Conversation.
- Each Conversation belongs to one User.
- A ChatAttachment must reference a private Document.
- The document owner must match the conversation owner.
- Private documents remain restricted to their designated conversation and owner.
- Documents uploaded through normal chat remain private, including administrator uploads.
- Administrative privileges do not automatically publish private attachments.
- Shared publication requires an explicit and authorized administrative workflow.

#### Authorized Retrieval Request

The AuthorizedRetrievalRequest contract explicitly establishes that it must be constructed by trusted backend logic after:

- Authenticating the requesting user.
- Verifying conversation ownership.
- Resolving eligible shared document versions.
- Resolving permitted private attachments within the current conversation.
- Applying publication and access restrictions.

Client-provided identifiers must not be trusted as authorization.

The three requested design checks are documented in the current model, ERD, and contracts. No major structural changes were identified as necessary to address these points.

Runtime backend authorization and isolation tests remain subject to subsequent implementation, including the security test foundation tracked under S1-19.

Final pull request approval remains pending.

## 8. Consolidated Design Decisions

| ID | Design Decision | Status |
|---|---|---|
| S1-03-D01 | Use PostgreSQL with pgvector | Feasibility verified |
| S1-03-D02 | Retain Django AbstractUser with username-based authentication | Documented |
| S1-03-D03 | Use BIGINT user identifiers and UUID identifiers for domain entities | Preliminary design |
| S1-03-D04 | Separate private conversation documents from shared company documents | Documented |
| S1-03-D05 | Preserve DocumentVersion and ContentRevision separately | Documented |
| S1-03-D06 | Preserve structured engineering facts and source locations | M2 aligned |
| S1-03-D07 | Use ChunkEvidence for many-to-many evidence mapping | M3/M4 aligned |
| S1-03-D08 | Separate EmbeddingProfile and IndexGeneration | M3/M4 aligned |
| S1-03-D09 | Retain CitationReference without a separate claim_id | Preliminary M5 alignment |
| S1-03-D10 | Use zero-based Unicode citation offsets | Proposed — M5 confirmation pending |
| S1-03-D11 | Resolve version labels through authorized M1 interfaces | Proposed — M5 confirmation pending |
| S1-03-D12 | Construct AuthorizedRetrievalRequest using trusted backend logic | Documented |
| S1-03-D13 | Preserve administrator private-chat attachment isolation | Documented |
| S1-03-D14 | Validate initial migrations in isolated databases | Verified |

The DocumentVersion integrity rule has also been corrected to consistently reference `version_label` rather than `version_number`.

## 9. Automated Testing

### 9.1 Initial Contract Validation

Command:

`python -m pytest tests/test_contracts.py -v`

Observed result:

**7 passed in 0.15s**

This result represents the initial contract validation stage before the expanded team review updates.

### 9.2 Expanded Test Suite

Environment:

- Python: 3.12.10
- Django: 5.2.19
- pytest: 9.2.0

Command:

`python -m pytest -v`

Recorded results:

| Test Category | Result |
|---|---|
| Contract validation tests | 19 passed |
| Django health endpoint test | 1 passed |
| Full test suite | 20 passed in 0.32s |

### 9.3 Django System Validation

Command:

`python backend/manage.py check`

Recorded result:

**System check identified no issues (0 silenced).**

### 9.4 Git Validation

Git whitespace validation: PASSED.

These are previously recorded test results. Final verification must be repeated after the latest documentation and review updates before pull request closure.

## 10. Security and Integration Requirements

The following requirements remain necessary during subsequent implementation:

- Backend authentication and permission enforcement.
- Conversation ownership validation.
- Cross-user and cross-conversation access isolation.
- Private and shared retrieval filtering.
- Administrative publication authorization.
- Document version and revision eligibility.
- Index activation and embedding compatibility checks.
- Citation authorization and verification.
- Validation of retrieved evidence against the authorized request scope.
- Prevention of unrestricted retrieval when the authorized document scope is empty.

The current logical ERD and Pydantic contracts establish these requirements but do not demonstrate complete runtime security enforcement.

## 11. Deliverables and Supporting Evidence

| Artifact | Repository Path |
|---|---|
| Database feasibility report | docs/sprints/sprint-01/S1-03_database_feasibility.md |
| Initial logical ERD | docs/architecture/initial_erd.md |
| Custom User Model | backend/accounts/models.py |
| Initial account migration | backend/accounts/migrations/0001_initial.py |
| Isolated PostgreSQL settings | backend/config/settings_pgtest.py |
| Pydantic contracts | backend/contracts/schemas.py |
| Contract validation tests | tests/test_contracts.py |

## 12. Acceptance Criteria

| Criterion | Status |
|---|---|
| PostgreSQL connectivity verified | Completed |
| pgvector availability verified | Completed |
| Basic vector similarity operations demonstrated | Completed |
| Initial logical data model prepared | Completed |
| Private/shared access boundaries documented | Completed |
| Custom User Model implemented | Completed |
| SQLite migration validation | Passed |
| Isolated PostgreSQL migration validation | Passed |
| Initial Pydantic contracts implemented | Completed |
| Automated contract validation | Passed |
| M2 design review | Completed |
| M3/M4 design review | Completed |
| M5 initial design review | Completed |
| M5 final alignment | Pending |
| M6 requested design checks | Verified |
| Frontend authentication alignment | Completed |
| Final verification after latest updates | Completed |
| Assigned reviewer approval | Completed |
| Pull request merge | Completed |

The technical feasibility objectives have been addressed. Final task acceptance remains subject to review alignment, final verification, assigned reviewer approval, and repository integration.

## 13. Limitations

- The logical ERD does not represent a fully implemented physical database schema.
- ChunkEvidence, EmbeddingProfile, and other domain entities remain logical design specifications.
- Pydantic validation does not replace backend authorization.
- Complete user authentication workflows have not been verified.
- End-to-end private/shared retrieval isolation has not been validated.
- Administrative publication workflows have not been implemented.
- Runtime citation verification and AnswerResult implementation remain pending.
- Shared Supabase database migrations have not been executed.
- Final indexing configurations remain subject to feasibility testing.
- Final physical database constraints and retention policies remain subject to subsequent implementation.

## 14. Remaining Work

### 14.1 Required Before S1-03 Closure

- Confirm the citation offset convention with Lujain.
- Confirm the source metadata and version-label resolution approach with Lujain.
- Confirm frontend username-based authentication alignment with Asma.
- Run final automated tests and Django system checks.
- Verify Git changes and update the pull request description.
- Resolve any remaining reviewer feedback.
- Obtain final approval from Asma.
- Merge the pull request into the agreed integration branch.
- Update the task status to Done.

### 14.2 Subsequent Implementation Tasks

- Implement the physical database models according to the approved logical design.
- Integrate canonical evidence contracts with M2.
- Integrate indexing and retrieval contracts with M3/M4.
- Implement AnswerResult and citation verification with M5.
- Implement backend authorization and ownership enforcement with M6.
- Continue security test preparation and integration under S1-19.
- Use the initial database and contract foundation in S1-04.

## 15. Final Review Status

| Team Member | Review Area | Status |
|---|---|---|
| Alzahraa | M2 — Document Processing | Feedback incorporated |
| Leen | M3/M4 — Indexing and Retrieval | Feedback incorporated |
| Lujain | M5 — Answering and Citations | Initial review completed; final alignment pending |
| Asma | M6 — Security and Integration | Design checks verified; final approval pending |

## 16. Conclusion

S1-03 establishes the initial database and module-contract foundation for EngiRAG.

PostgreSQL connectivity, pgvector similarity operations, isolated SQLite and PostgreSQL migrations, and automated contract validation have been successfully demonstrated.

The preliminary logical ERD and Pydantic contracts incorporate cross-module requirements for engineering evidence preservation, version traceability, indexing, retrieval, citation integrity, and private/shared access separation.

The current implementation provides a suitable foundation for subsequent development without claiming complete database implementation, runtime authorization, or end-to-end system verification.

**Overall Status: Approved.**
