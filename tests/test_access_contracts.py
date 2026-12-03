"""CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R002: the Contract class and its SOQL access contract."""

import asyncio
import re
import sys
from pathlib import Path

import pytest
from scion_sdk.access_contract import parse_access_contracts
from scion_sdk.connector import build_server

ONTOLOGY = Path(__file__).resolve().parents[1] / "salesforce_agent" / "ontology"


def _contracts():
    text = (ONTOLOGY / "access_contracts.ttl").read_text()
    return {c.entity: c for c in parse_access_contracts(text)}


@pytest.mark.spec("CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R002")
def test_contract_class_and_soql_contract(monkeypatch):
    ontology = (ONTOLOGY / "salesforce.ttl").read_text()
    assert re.search(
        r"^:Contract a owl:Class ;\s+rdfs:subClassOf core:CustomerContract", ontology, re.M
    )

    contract = _contracts()["contract"]
    assert contract.class_iri.endswith("/connector/salesforce#Contract")
    assert contract.access_kind == "mcp_tool"
    assert contract.key_field == "Id"
    assert {field for _, field in contract.predicates} == {"Status", "EndDate"}
    for prop, _ in contract.predicates:
        # Core properties are referenced by their core IRI, never declared by the pack.
        assert prop.startswith("https://knuckles-team.github.io/ontology/core#")
        assert f":{prop.rsplit('#', 1)[-1]} a owl:" not in ontology

    monkeypatch.setattr(sys, "argv", ["salesforce-agent"])

    async def served():
        _, mcp = build_server("salesforce_agent", command_args=[])
        return {t.name: t for t in await mcp.list_tools()}

    tool = asyncio.run(served())[contract.operation]
    assert tool.name == "salesforce_soql_query"
    assert set(contract.parameters) <= set(tool.parameters["properties"])
