# Configuration, trust, and privacy

This page is the operator contract for `salesforce-agent`. Package-specific endpoint,
authentication, tool-toggle, and model settings remain documented in the
repository README and the installed command's `--help` output. Runtime values
must be injected by the launcher; they do not belong in source, packaged skill
content, traces, or generated reports.

## Capability configuration

The current capability surface is defined by three versioned artifacts:

- the typed MCP tools described in the README and `docs/usage.md`;
- the compact canonical skill plus any specialist `WORKFLOW.md` procedures;
- `connector_manifest.yml` and its ontology, mappings, shapes, fixtures,
  migrations, tool-schema fingerprints, and certification metadata.

Treat those artifacts as a unit during release and deployment. Do not enable a
skill whose certification or tool-schema fingerprint does not match the
installed package. Use the compact/intent-oriented tool surface for delegated
agents; expose verbose per-operation tools only for compatibility or debugging.

## Runtime values and secrets

- Supply service endpoints, tenant identifiers, credentials, and model keys
  through environment variables or a mounted secret provider.
- Use non-personal agent aliases and opaque tenant/correlation identifiers.
- Keep developer directories, workstation names, and deployment hostnames out
  of checked-in configuration.
- Bind network transports to an explicitly chosen interface and require the
  deployment's MCP authentication policy before accepting remote traffic.
- Enable optional agent, embedding, evolution, or observability features only
  when their dependencies and backends are configured and healthy.

The checked-in examples use `localhost` for loopback-only development and
`example.invalid` for replaceable network endpoints. Neither value is a
production default.

## TLS trust

Certificate verification is required. For a private certificate authority,
mount a PEM bundle containing the required intermediate and root certificates,
then configure the client environment with `SSL_CERT_FILE` and, for
Requests-compatible clients, `REQUESTS_CA_BUNDLE`. When `uvx` must use the
native platform trust store while resolving packages, set `UV_NATIVE_TLS=true`.

Do not disable verification to work around an incomplete server chain. Keep CA
bundle locations environment-configured and stable for the runtime; never embed
a workstation path or certificate material in MCP configuration.

## Privacy and data governance

The default observability posture is metadata-only. Do not persist prompts,
message bodies, tool inputs/results, document content, raw traces, credentials,
local paths, hostnames, or personal identity unless an approved data contract
explicitly requires it. Keep Langfuse or OTLP content capture disabled unless a
reviewed retention and access policy authorizes it.

When connector ingestion is enabled, each change must carry tenant, ACL,
classification, retention, provenance, and checkpoint/delta metadata. Reject or
quarantine records that cannot satisfy that contract; never silently widen a
tenant scope. Logs and reports should contain counts, status, and opaque
references only.

## Deployment verification

1. Validate the capability bundle and skill metadata against the installed tool
   schemas.
2. Confirm required secrets are present without printing their values.
3. Check the complete TLS chain with certificate verification enabled.
4. Exercise health/readiness and one least-privilege read operation.
5. Confirm traces arrive under the expected opaque tenant/run identifiers and
   contain no captured content.
6. Record only sanitized pass/fail evidence and version identifiers.

## Settings reference

Every `SALESFORCE_*` setting read by the package, with its default. The
authentication flows and which settings each requires are in the auth-flow
matrix on the [Overview](overview.md) page.

| Setting | Default | Meaning |
|---------|---------|---------|
| `SALESFORCE_INSTANCE_URL` | none | My Domain instance URL. Required for `client_credentials` and static tokens. |
| `SALESFORCE_LOGIN_URL` | derived | Override the OAuth login host. Otherwise `https://login.salesforce.com`, or `https://test.salesforce.com` when `SALESFORCE_SANDBOX` is true. |
| `SALESFORCE_SANDBOX` | `False` | Authenticate against a sandbox org. |
| `SALESFORCE_API_VERSION` | `v62.0` | REST API version used in request paths. |
| `SALESFORCE_AUTH_FLOW` | auto-detected | Pin one flow: `client_credentials`, `refresh_token`, `jwt_bearer` or `access_token`. |
| `SALESFORCE_CLIENT_ID` / `SALESFORCE_CLIENT_SECRET` | none | Connected App consumer key and secret. |
| `SALESFORCE_REFRESH_TOKEN` | none | Refresh-token flow credential. |
| `SALESFORCE_JWT_SUBJECT`, `SALESFORCE_JWT_PRIVATE_KEY`, `SALESFORCE_JWT_PRIVATE_KEY_PATH`, `SALESFORCE_JWT_AUDIENCE` | none | JWT bearer flow: user, key (inline or file) and optional audience override. |
| `SALESFORCE_ACCESS_TOKEN` | none | Static access token for testing or externally managed sessions. |
| `SALESFORCE_TOKEN_TTL_SECONDS` | `1800` | Cache lifetime when the token response carries no `expires_in`. |
| `SALESFORCE_TIMEOUT` | `30` | HTTP timeout in seconds. |
| `SALESFORCE_TLS_PROFILE`, `SALESFORCE_TLS_PROFILE_REF` | system trust | Named outbound TLS policy; the reference supplies runtime-only trust material without storing machine-specific paths. |
| `SALESFORCE_MAX_QUERY_RECORDS` | `2000` | Per-call cap on auto-paginated SOQL results. |
| `SALESFORCE_BULK_RESULTS_MAX_BYTES` | `5000000` | Per-call cap on Bulk API 2.0 result downloads, in bytes. |
| `SALESFORCE_REPORT_MAX_ROWS` | `2000` | Row note for synchronous reports (the platform caps detail rows at 2000). |

Tokens are refreshed transparently and secrets are redacted from errors and
logs. `.env.example` carries the full annotated list, including the transport
(`HOST`, `PORT`, `TRANSPORT`), telemetry and authorization-middleware settings
shared by every connector.
