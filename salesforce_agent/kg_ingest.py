"""Medulla ingestion for Salesforce CRM records.

The salesforce-agent connector pushes CRM records into the ONE medulla
knowledge graph as typed OWL nodes (``:Account``/``:Contact``/``:Opportunity``/
``:Lead`` + ``:Person`` owner) + links through ``scion_sdk.ingest`` --
the generated ``SourceIngest`` client, not a local ingestion helper. Nodes use
canonical ``node_type`` and edges use canonical ``relationship``.
CONCEPT:AU-KG.ingest.enterprise-source-extractor.
"""

from __future__ import annotations

import hashlib
import logging
from pathlib import Path
from typing import Any

from scion_sdk.ingest import (
    ContractSource,
    IngestError,
    KnowledgeIngest,
    SourceStream,
)

logger = logging.getLogger("salesforce_agent.kg")

#: The local declaration the engine must have accepted: the connector's mappings.
_DECLARATION = Path(__file__).parent / "ontology" / "mappings" / "source.yaml"

#: The contract every binding of this connector runs under; its digest is the
#: SHA-256 of the shipped mapping declaration.
CONTRACT = ContractSource(digest=hashlib.sha256(_DECLARATION.read_bytes()).hexdigest())

STREAM = SourceStream.for_package(__package__.split(".")[0], "salesforce", CONTRACT)


# --------------------------------------------------------------------------- #
# Record → typed-node mappers
# --------------------------------------------------------------------------- #
def _node_id(sobject: str, record_id: Any) -> str:
    return f"salesforce:{sobject}:{record_id}"


def _owner_edge(
    entities: list[dict[str, Any]],
    relationships: list[dict[str, Any]],
    node_id: str,
    owner_id: Any,
) -> None:
    """Reuse the shared :Person for the OwnerId and link :ownedBy."""
    if not owner_id:
        return
    pid = f"salesforce:User:{owner_id}"
    entities.append({"id": pid, "node_type": "Person", "externalToolId": str(owner_id)})
    relationships.append({"source": node_id, "target": pid, "relationship": "ownedBy"})


def map_accounts(
    records: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    entities: list[dict[str, Any]] = []
    relationships: list[dict[str, Any]] = []
    for rec in records or []:
        rid = rec.get("Id")
        if not rid:
            continue
        nid = _node_id("Account", rid)
        entities.append(
            {
                "id": nid,
                "node_type": "Account",
                "name": rec.get("Name"),
                "industry": rec.get("Industry"),
                "accountType": rec.get("Type"),
                "website": rec.get("Website"),
                "annualRevenue": rec.get("AnnualRevenue"),
                "salesforceId": str(rid),
                "externalToolId": str(rid),
            }
        )
        _owner_edge(entities, relationships, nid, rec.get("OwnerId"))
    return entities, relationships


def map_contacts(
    records: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    entities: list[dict[str, Any]] = []
    relationships: list[dict[str, Any]] = []
    for rec in records or []:
        rid = rec.get("Id")
        if not rid:
            continue
        nid = _node_id("Contact", rid)
        entities.append(
            {
                "id": nid,
                "node_type": "Contact",
                "name": rec.get("Name"),
                "email": rec.get("Email"),
                "title": rec.get("Title"),
                "phone": rec.get("Phone"),
                "salesforceId": str(rid),
                "externalToolId": str(rid),
            }
        )
        account_id = rec.get("AccountId")
        if account_id:
            relationships.append(
                {
                    "source": nid,
                    "target": _node_id("Account", account_id),
                    "relationship": "worksAtAccount",
                }
            )
        _owner_edge(entities, relationships, nid, rec.get("OwnerId"))
    return entities, relationships


def map_opportunities(
    records: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    entities: list[dict[str, Any]] = []
    relationships: list[dict[str, Any]] = []
    for rec in records or []:
        rid = rec.get("Id")
        if not rid:
            continue
        nid = _node_id("Opportunity", rid)
        entities.append(
            {
                "id": nid,
                "node_type": "Opportunity",
                "name": rec.get("Name"),
                "stageName": rec.get("StageName"),
                "amount": rec.get("Amount"),
                "closeDate": rec.get("CloseDate"),
                "isClosed": rec.get("IsClosed"),
                "isWon": rec.get("IsWon"),
                "salesforceId": str(rid),
                "externalToolId": str(rid),
            }
        )
        account_id = rec.get("AccountId")
        if account_id:
            relationships.append(
                {
                    "source": nid,
                    "target": _node_id("Account", account_id),
                    "relationship": "opportunityForAccount",
                }
            )
        _owner_edge(entities, relationships, nid, rec.get("OwnerId"))
    return entities, relationships


def map_leads(
    records: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    entities: list[dict[str, Any]] = []
    relationships: list[dict[str, Any]] = []
    for rec in records or []:
        rid = rec.get("Id")
        if not rid:
            continue
        nid = _node_id("Lead", rid)
        entities.append(
            {
                "id": nid,
                "node_type": "Lead",
                "name": rec.get("Name"),
                "company": rec.get("Company"),
                "leadStatus": rec.get("Status"),
                "email": rec.get("Email"),
                "isConverted": rec.get("IsConverted"),
                "salesforceId": str(rid),
                "externalToolId": str(rid),
            }
        )
        conv_acct = rec.get("ConvertedAccountId")
        if conv_acct:
            relationships.append(
                {
                    "source": nid,
                    "target": _node_id("Account", conv_acct),
                    "relationship": "convertedToAccount",
                }
            )
        conv_opp = rec.get("ConvertedOpportunityId")
        if conv_opp:
            relationships.append(
                {
                    "source": nid,
                    "target": _node_id("Opportunity", conv_opp),
                    "relationship": "convertedToOpportunity",
                }
            )
        _owner_edge(entities, relationships, nid, rec.get("OwnerId"))
    return entities, relationships


_MAPPERS = {
    "Account": map_accounts,
    "Contact": map_contacts,
    "Opportunity": map_opportunities,
    "Lead": map_leads,
}

# The SOQL SELECT field lists used by the ingest tool per sObject.
INGEST_QUERIES: dict[str, str] = {
    "Account": (
        "SELECT Id, Name, Industry, Type, Website, AnnualRevenue, OwnerId FROM Account"
    ),
    "Contact": (
        "SELECT Id, Name, Email, Title, Phone, AccountId, OwnerId FROM Contact"
    ),
    "Opportunity": (
        "SELECT Id, Name, StageName, Amount, CloseDate, IsClosed, IsWon, "
        "AccountId, OwnerId FROM Opportunity"
    ),
    "Lead": (
        "SELECT Id, Name, Company, Status, Email, IsConverted, ConvertedAccountId, "
        "ConvertedOpportunityId, OwnerId FROM Lead"
    ),
}


async def ingest_records(
    sobject: str,
    records: list[dict[str, Any]],
    *,
    ingest: KnowledgeIngest | None = None,
) -> dict[str, int]:
    """Map a batch of ``sobject`` records → typed nodes/links and ingest them."""
    mapper = _MAPPERS.get(sobject)
    if mapper is None:
        raise IngestError(f"unsupported Salesforce object: {sobject!r}")
    entities, relationships = mapper(records)
    return await STREAM.entities(entities, relationships, ingest=ingest)
