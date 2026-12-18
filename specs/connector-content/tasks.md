# CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Tasks run producer first; a checked task has landed.

- [ ] T001 [US1] CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R003 Record the `coversService` source (BLOCKED, owner: operator).
- [x] T002 [US2] CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R001 Default content.
- [ ] T003 [US3] CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R002 Declare the Contract class and an SOQL access contract.
- [ ] T004 [US1] CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R004 Destructive operations use the SDK's one declaration and guard.
- [x] T005 [US4] CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R005 The pack extends only the core ontology.
- [x] T006 [US1] CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R006 Run on the scion-sdk the connector declares: bind the installed-version test.
- [ ] T007 [US1] CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R007 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [ ] T008 [US1] CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R008 CRM data steward agent: keep CRM records correct and complete through verified, auditable writes.
- [ ] T009 [US1] CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R009 Salesforce operator agent.
- [ ] T010 [US1] CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R010 Sales analyst agent.
- [ ] T011 [US1] CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R011 The connector declares what it provides to the core.
- [ ] T012 [US1] CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R013 Every prompt states what it changes and waits for approval on each destructive tool it names.
- [ ] T013 [US1] CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R014 Every hand-written tool states its effect: read, write or destructive.
- [ ] T014 [US1] CONN-SALESFORCE-AGENT-CONNECTOR-CONTENT-R015 A destructive tool runs only on the owner's approval, bound to its call.
