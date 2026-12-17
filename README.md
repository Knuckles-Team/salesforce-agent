# Salesforce

[Pages](https://knuckles-team.github.io/salesforce-agent/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=salesforce-agent) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/salesforce-agent)](https://pypi.org/project/salesforce-agent/) [![License](https://img.shields.io/pypi/l/salesforce-agent)](LICENSE) [![CI](https://github.com/Knuckles-Team/salesforce-agent/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/salesforce-agent/actions/workflows/connector.yml)

Query, read and change Salesforce records and run bulk jobs and reports, with every destructive call refused until you confirm it.

## What you can ask

- How many open opportunities does the Acme account have, and who owns them?
- Load this CSV of contacts into Salesforce as a bulk job and tell me which rows failed.
- Which fields does the Case object have, and what are my org's API limits today?

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Salesforce tools")`. Arbora serves this connector as the fleet server `salesforce-agent`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `salesforce-agent`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install salesforce-agent
SALESFORCE_INSTANCE_URL=https://yourorg.my.salesforce.com SALESFORCE_CLIENT_ID=3MVG9... SALESFORCE_CLIENT_SECRET=your-client-secret salesforce-agent --transport stdio
```

## Example

Runs a SOQL query and returns the matching accounts; nothing in the org changes.

```python
act(
    op="fleet.call",
    params={
        "server": "salesforce-agent",
        "tool": "salesforce_soql_query",
        "arguments": {"soql": "SELECT Id, Name FROM Account WHERE Name LIKE 'Acme%' LIMIT 5"},
    },
)
```

## Tools by purpose

29 tools; 15 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Query | Run SOQL queries and SOSL searches, and read the query plan. | none |
| Records | Read, create, update, upsert and delete single records or batches of up to 200. | `salesforce_records_collections_create`, `salesforce_records_collections_delete`, `salesforce_records_collections_update`, `salesforce_records_composite`, `salesforce_records_create`, `salesforce_records_delete`, `salesforce_records_update`, `salesforce_records_upsert` |
| Describe | Look up the objects, fields, record counts and API limits of your org. | none |
| Bulk jobs | Upload a CSV as a bulk job, follow it and download its results. | `salesforce_bulk_abort`, `salesforce_bulk_close`, `salesforce_bulk_create_ingest_job`, `salesforce_bulk_delete_job`, `salesforce_bulk_upload` |
| Organisation and reports | Read the organisation record, the integration user and run reports. | none |
| Knowledge graph | Load Salesforce CRM records into the knowledge graph as typed nodes. | `salesforce_ingest_crm` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `SALESFORCE_INSTANCE_URL` | yes | Your My Domain URL. |
| `SALESFORCE_CLIENT_ID` | yes | The consumer key of your Connected App. |
| `SALESFORCE_CLIENT_SECRET` | yes | The consumer secret of your Connected App. |
| `SALESFORCE_AUTH_FLOW` | no | Force one flow: client_credentials, refresh_token, jwt_bearer or access_token. |
| `SALESFORCE_SANDBOX` | no | Set to true for a sandbox org. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
