# Design Notes

## B1 — Screening Report Access & Idempotency Key
- **Access boundary:** `ScreeningReport` resolves through `Tenant.property_id` -> `Property.landlord_account_id` and is checked against `PropertyManager.landlord_account_id`. Missing tenants, missing properties, or mismatched IDs fail closed (`False`).
- **Idempotency key:** `(landlord_account_id, report_id, actor_id)` for access checks, and `(landlord_account_id, resource_address, plan_path)` for repeated cost-check evaluations.

## B2 — MCP Wrapper (`mcp_server/server.py`)
- **Single tool (`check_plan`):** Takes `plan_path` and returns structured output including `missing_addresses` rather than only a process exit code.
- **Tag & action rules:** Checks `"create"` and `"update"` (including `["delete", "create"]` replacements), skips `"no-op"`, `"read"`, and pure `"delete"`, ignores resources without a `tags` key in `change.after`, prefers `tags_all` over `tags`, and validates `landlord_account_id` instead of `tenant_id`.

## Non-Obvious Decisions & Alternatives
- **Structured dict over exit code or plain string:** Returns `passed`, `missing_count`, `missing_addresses`, and `required_tag` so callers can inspect exact addresses programmatically.
- **Fail-closed on missing parent records:** Returns `False` when a `Tenant` or `Property` is missing instead of defaulting to a landlord account.
