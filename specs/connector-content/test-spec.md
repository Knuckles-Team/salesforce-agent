# CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R003` | `tests/test_covers_service_source.py::test_covers_service_source_is_mapped` (planned) | The blocked register lists `coversService` with its reason. |
| T-002 | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py::test_default_content_surfaces` (planned) | `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. |
| T-003 | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R002` | `tests/test_access_contracts.py::test_contract_class_and_soql_contract` (planned) | Test: `tests/test_access_contracts.py::test_contract_class_and_soql_contract` (L2) runs the connector ontology certification. |
| T-004 | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R004` | `tests/test_salesforce_mcp_validation.py::TestDestructiveGatingThroughTools::test_declared_operations_are_destructive_tools_that_ask_first` | Each of the four served tools has `destructiveHint` true and a `confirm` argument and none has `allow_destructive`; a call without `confirm` sends no request. |
| T-005 | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R005` | `tests/test_ontology_extends_core.py::test_pack_declares_no_core_term` | The served Turtle declares none of the listed core terms. |

## Negative and boundary cases

Each proving test above includes the refusal or error case that its row names. A vendor outage or an unauthorised call must return the SDK typed error.

## Quality and release proof

Run `uv run pytest tests` and `pre-commit run --all-files` from the repository root. A planned test is added by the code change that lands the row.

## Row test entries

- `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R006`: `tests/test_scion_0_16.py::test_the_scion_sdk_0_16_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.16.0,<0.17, reads uv.lock for a resolved 0.16.x scion-sdk, and imports the SDK RefusalError the served refusals ride on.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R006` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R006` (the bound test fails when a pin leaves the 0.16 line or the lock resolves another line) |
