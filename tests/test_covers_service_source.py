"""CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R003: the blocked register keeps
the `coversService` source until an operator names it.

The row's outcome while blocked: the register entry in
``specs/connector-content/tasks.md`` names `coversService` with its reason,
stays unchecked, and no mapping invents the source field in the meantime —
the supply-chain report then abstains ``Uncovered`` (MEDULLA-SUPPLY-VOCAB-R008.3).
"""

from __future__ import annotations

from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
TASKS = ROOT / "specs" / "connector-content" / "tasks.md"
MAPPINGS = ROOT / "salesforce_agent" / "ontology" / "mappings"


@pytest.mark.spec("CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R003")
def test_covers_service_source_is_mapped() -> None:
    """The blocked register lists ``coversService`` with its reason."""
    entries = [
        line
        for line in TASKS.read_text(encoding="utf-8").splitlines()
        if "CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R003" in line
    ]
    assert len(entries) == 1, "the register keeps exactly one entry for the row"
    entry = entries[0]
    assert entry.lstrip().startswith("- [ ]"), (
        "the entry stays unchecked while the source field is unnamed"
    )
    assert "coversService" in entry
    assert "BLOCKED" in entry and "operator" in entry, (
        "the entry names its reason: an operator must name the field"
    )


@pytest.mark.spec("CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R003")
def test_no_mapping_invents_the_source_until_named() -> None:
    """Until the operator names the field, no mapping declares ``coversService``."""
    declared = [
        path
        for path in sorted(MAPPINGS.rglob("*"))
        if path.is_file() and "coversService" in path.read_text(encoding="utf-8")
    ]
    assert not declared, f"coversService must not be mapped before it is named: {declared}"
