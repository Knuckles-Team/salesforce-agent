"""What Salesforce provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
The ``PROFILE`` block is what the README and the connector page are rendered from.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Query, read and change Salesforce records and run bulk jobs and reports, "
        "with every destructive call refused until you confirm it."
    ),
    asks=(
        "How many open opportunities does the Acme account have, and who owns them?",
        "Load this CSV of contacts into Salesforce as a bulk job and tell me which rows failed.",
        "Which fields does the Case object have, and what are my org's API limits today?",
    ),
    example=ProfileExample(
        tool="salesforce_soql_query",
        arguments={"soql": "SELECT Id, Name FROM Account WHERE Name LIKE 'Acme%' LIMIT 5"},
        text="Runs a SOQL query and returns the matching accounts; nothing in the org changes.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Query",
            can_do="Run SOQL queries and SOSL searches, and read the query plan.",
            tools=("salesforce_soql_*",),
        ),
        ProfilePurpose(
            purpose="Records",
            can_do="Read, create, update, upsert and delete single records or batches of up to 200.",
            tools=("salesforce_records_*",),
        ),
        ProfilePurpose(
            purpose="Describe",
            can_do="Look up the objects, fields, record counts and API limits of your org.",
            tools=("salesforce_describe_*",),
        ),
        ProfilePurpose(
            purpose="Bulk jobs",
            can_do="Upload a CSV as a bulk job, follow it and download its results.",
            tools=("salesforce_bulk_*",),
        ),
        ProfilePurpose(
            purpose="Organisation and reports",
            can_do="Read the organisation record, the integration user and run reports.",
            tools=("salesforce_admin_*",),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Load Salesforce CRM records into the knowledge graph as typed nodes.",
            tools=("salesforce_ingest_crm",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="SALESFORCE_INSTANCE_URL",
            required=True,
            meaning="Your My Domain URL.",
            example="https://yourorg.my.salesforce.com",
        ),
        ProfileSetting(
            name="SALESFORCE_CLIENT_ID",
            required=True,
            meaning="The consumer key of your Connected App.",
            example="3MVG9...",
        ),
        ProfileSetting(
            name="SALESFORCE_CLIENT_SECRET",
            required=True,
            meaning="The consumer secret of your Connected App.",
            example="your-client-secret",
        ),
        ProfileSetting(
            name="SALESFORCE_AUTH_FLOW",
            required=False,
            meaning="Force one flow: client_credentials, refresh_token, jwt_bearer or access_token.",
        ),
        ProfileSetting(
            name="SALESFORCE_SANDBOX",
            required=False,
            meaning="Set to true for a sandbox org.",
        ),
    ),
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="Salesforce",
    profile=PROFILE,
)
