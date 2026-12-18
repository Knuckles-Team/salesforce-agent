# CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R003` | `tests/test_covers_service_source.py::test_covers_service_source_is_mapped` (planned) | The blocked register lists `coversService` with its reason. |
| T-002 | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py::test_default_content_surfaces` (planned) | `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. |
| T-003 | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R002` | `tests/test_access_contracts.py::test_contract_class_and_soql_contract` (planned) | Test: `tests/test_access_contracts.py::test_contract_class_and_soql_contract` (L2) runs the connector ontology certification. |
| T-004 | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R004` | `tests/test_salesforce_mcp_validation.py::TestDestructiveGatingThroughTools::test_declared_operations_are_destructive_tools_that_ask_first` | Each of the four served tools has `destructiveHint` true and a `confirm` argument and none has `allow_destructive`; a call without `confirm` sends no request. |
| T-005 | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R005` | `tests/test_ontology_extends_core.py::test_pack_declares_no_core_term` | The served Turtle declares none of the listed core terms. |
| T-006 | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R008` | `tests/test_agent_rows.py` | The prompt `salesforce-crm-data-steward` has exactly one row and the row names only tools the prompt holds. |
| T-007 | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R009` | `tests/test_agent_rows.py` | The prompt `salesforce-operator` has exactly one row and the row names only tools the prompt holds. |
| T-008 | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R010` | `tests/test_agent_rows.py` | The prompt `salesforce-sales-analyst` has exactly one row and the row names only tools the prompt holds. |
| T-009 | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R011` | `tests/test_connector_declaration.py::test_the_declaration_names_only_what_the_connector_serves` | Test: every named tool and parameter is served. |
| T-010 | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R013` | `tests/test_prompt_approval.py::test_every_prompt_waits_for_approval_on_the_destructive_tools_it_names` | — builds the real server, asserts  every audited tool carries the destructive declaration, every prompt lists the destructive tools it names for approval and states what it changes, and a prompt that drops the approval is refused. |

## Negative and boundary cases

Each proving test above includes the refusal or error case that its row names. A vendor outage or an unauthorised call must return the SDK typed error.

## Quality and release proof

Run `uv run pytest tests` and `pre-commit run --all-files` from the repository root. A planned test is added by the code change that lands the row.

## Row test entries

- `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R006`: `tests/test_scion_sdk_served.py::test_the_installed_scion_sdk_satisfies_every_declared_requirement` — reads every scion-sdk requirement from pyproject.toml, asserts the installed scion-sdk satisfies each, and drives the SDK RefusalError the served refusals ride on.
- `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R007`: `tests/test_surface_aggregator.py::test_the_served_surface_is_byte_identical` (planned): the served surface reads byte-identical through the declaration module alone and through the aggregator's reachable modules.
- `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R012`: `tests/test_tool_effects.py::test_every_served_tool_states_read_only_destructive_or_an_effect` — builds the real server and asserts every tool states its effect.


## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R006` | n/a: the row reads a manifest and the installed distribution, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: an unsatisfied requirement fails the bound test whole | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R006` (the bound test fails when the installed scion-sdk leaves a declared range) |
| `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R007` | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R007` (a malformed aggregator re-export refuses at the reader, naming the module and the line). | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R007` (the reader follows the aggregator's in-package imports; without the reachable modules it reads nothing rather than a partial surface). | n/a: the audit reads the package offline and holds no shared state. | n/a: the audit reads every reachable module in one run and reports all gaps at once. | n/a: the read is deterministic over the package content. | n/a: the read sets no limit and walks the package only. | n/a: the audit reads the package and holds no credentials. | n/a: the re-export is a module shape inside the package; a rollback restores the single-module declaration file. |
| `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R008` | n/a: the declaration is authored code | n/a: it needs only the SDK | n/a: read once at start | n/a: built whole | n/a: deterministic | n/a: bounded | n/a: it gates certification only | n/a: older SDKs never import the module |
| `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R013` | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R013` (a prompt that drops the approval fails the proving test) | n/a: the row changes static prompt text and one declaration; it holds no runtime state | n/a: the declaration and the prompts are read together by the proving test | n/a: reading a declaration is repeatable | n/a: the row sets no limit | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R013` (the destructive declaration is what the caller's approval rules read) | n/a: removing the row restores the prior declaration and prompt text |
| `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R013` | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R013` (a served tool that states no effect fails the proving test) | n/a: the row declares a static table; it holds no runtime state | n/a: the row declares a static table; it holds no runtime state | n/a: the declaration and the served tools are read together by the proving test | n/a: reading a declaration is repeatable | n/a: the row sets no limit | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R013` (the effect declaration is what the caller's approval rules read) | n/a: removing the row restores the prior declaration |
| `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R015` | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R015` (a destructive call without approval is refused; one approved for other arguments is refused) | n/a: the approval is single use and held by the SDK verifier | n/a: the approval is single use and held by the SDK verifier | n/a: the refusal and the approved call are separate tests | n/a: a spent approval refuses `approval_spent` | n/a: the row sets no limit | `CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R015` (the refusal code names the missing approval) | n/a: removing the row restores the unguarded tools |
