# Salesforce

Connects to Salesforce to query records with SOQL, read report and org details, and create, update or delete records in bulk.

**Ask your agent**

- Which accounts were created last month?
- What does the latest sales report show?
- Which fields does the contact object have?

**Use it through Arbora.** Connect your assistant once with `arbora plugin install --harness <your harness>`,
then ask in plain words, or look for its tools with `find(intent="Salesforce tools")`. [How to use Arbora](/use/).

**Install it on its own**

```
pip install salesforce-agent
```

**What needs your approval.** Anything that changes data asks first, for example `salesforce_bulk_abort`, `salesforce_bulk_close`, `salesforce_bulk_create_ingest_job`, `salesforce_bulk_delete_job`.

## Overview

`salesforce-agent` wraps the Salesforce REST API with typed, deterministic MCP tools
and an optional Pydantic-AI agent server. It provides:

- **`Api`** — a Python client (`salesforce_agent.api_client.Api`) composed from
  per-domain mixins covering SOQL/SOSL queries, record CRUD with composite and
  collections batching, metadata describe, Bulk API 2.0 ingest, and org
  administration. No `simple-salesforce`: every endpoint is a documented thin call
  with its Salesforce API doc URL cited in the docstring.
- **Typed MCP tools** — one tool per Salesforce operation
  (`salesforce_soql_query`, `salesforce_records_create`, `salesforce_describe_sobject`,
  `salesforce_bulk_create_ingest_job`, `salesforce_admin_user_info`, ...).
- **An A2A agent server** — a Pydantic-AI graph agent (console script
  `salesforce-agent`) that calls the MCP tool surface and exposes an AG-UI web
  interface.

Safety is built in: destructive paths (record delete, collections delete, bulk
delete/hardDelete) ask the caller to confirm (`confirm=true`) before any request, result
surfaces are size-capped, and secrets are redacted from errors and logs.

The connector remains inactive when credentials are absent: configure
`SALESFORCE_INSTANCE_URL` and one OAuth2 flow to connect it to an org.

## Explore the documentation

<div class="grid cards" markdown>

- :material-rocket-start: **[Installation](installation.md)** — pip, source, extras, and the prebuilt Docker image.
- :material-server-network: **[Deployment](deployment.md)** — run the MCP and agent servers, Docker Compose.
- :material-console: **[Usage](usage.md)** — the MCP tools, the `Api` client, and the CLI.
- :material-sitemap: **[Overview](overview.md)** — the typed tool surface and architecture.
- :material-tag-multiple: **[Concepts](concepts.md)** — the `CONCEPT:SFDC-*` registry.

</div>

## Quick start

```bash
pip install "salesforce-agent[mcp]"
salesforce-mcp                     # stdio MCP server (default transport)
```

Connect it to a Salesforce org:

```bash
export SALESFORCE_INSTANCE_URL=https://yourorg.my.salesforce.com
export SALESFORCE_CLIENT_ID=<consumer-key>
export SALESFORCE_CLIENT_SECRET=<consumer-secret>
salesforce-mcp --transport streamable-http --host 0.0.0.0 --port 8000
```

See **[Installation](installation.md)** and **[Deployment](deployment.md)** for the
full matrix (PyPI extras, Docker image, all transports, the agent server).

!!! note "Backing platform"
    Salesforce is a managed SaaS platform — there is no self-hosted deployment
    recipe, so this site intentionally omits the *Backing Platform* page that
    connectors to self-hostable systems carry.

## Spec delivery

The [spec delivery dashboard](spec-delivery/) reports the generated delivery
status for this connector.
