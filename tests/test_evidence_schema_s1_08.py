import json
from pathlib import Path

from contracts.schemas import EvidenceRecord

EXAMPLES = (
    Path(__file__).resolve().parents[1]
    / "docs"
    / "architecture"
    / "evidence_examples_v0.json"
)


def load_records():
    data = json.loads(EXAMPLES.read_text(encoding="utf-8"))
    return [EvidenceRecord.model_validate(item) for item in data]


def test_examples_validate_against_contract():
    records = load_records()
    assert len(records) == 2
    assert {record.evidence_type.value for record in records} == {"TEXT", "TABLE"}


def test_ids_values_units_and_locations_survive_save_and_read(tmp_path):
    records = load_records()
    target = tmp_path / "evidence.json"
    target.write_text(
        json.dumps([record.model_dump(mode="json") for record in records]),
        encoding="utf-8",
    )
    loaded = [
        EvidenceRecord.model_validate(item)
        for item in json.loads(target.read_text(encoding="utf-8"))
    ]
    paragraph, table = loaded
    assert paragraph.evidence_id == records[0].evidence_id
    assert paragraph.source.document_id == records[0].source.document_id
    assert paragraph.source_locations[0].pdf_page_index == 1
    assert paragraph.source_locations[0].printed_page_label == "1"

    fact = table.engineering_facts[0]
    assert fact.equipment_identifier == "P-101"
    assert fact.parameter_name == "Rated flow"
    assert fact.value_text == "45.0"
    assert fact.unit == "m3/h"
    assert fact.source_cell_range == "A3:D3"
    assert table.source_locations[0].cell_range == "A3:F3"
    assert table.source_locations[0].pdf_page_index == 2
    assert table.source_locations[0].printed_page_label == "2"


def test_missing_tool_confidence_stays_null():
    for record in load_records():
        assert record.extraction_confidence is None


def test_inventory_id_mapping_is_recorded_in_examples():
    records = load_records()
    for record in records:
        # DOC-001 is mapped to this UUID in the Evidence Field Dictionary.
        assert str(record.source.document_id) == "be100ec3-a830-557b-ac90-52e3ddd14212"
        assert record.source.visibility_scope.value == "SHARED"
        assert record.source.owner_id is None
        assert record.source.conversation_id is None
