"""MCP server exposing the `check_plan` tool for Haven cost-tag validation."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from mcp.server import MCPServer

REQUIRED_TAG = "landlord_account_id"
CHECK_ACTIONS = {"create", "update"}

mcp = MCPServer("haven-cost-tag-check")


def find_missing_landlord_tags(plan_path: str | Path) -> list[str]:
    """Return resource addresses with create/update/replace changes missing `landlord_account_id`."""
    raw_text = Path(plan_path).read_text(encoding="utf-8")
    plan_data: dict[str, Any] = json.loads(raw_text)
    resource_changes = plan_data.get("resource_changes") or []

    missing_addresses: list[str] = []

    for entry in resource_changes:
        change = entry.get("change") or {}
        actions = set(change.get("actions") or [])

        if not (actions & CHECK_ACTIONS):
            continue

        after = change.get("after")
        if not isinstance(after, dict) or "tags" not in after:
            continue

        if "tags_all" in after and isinstance(after["tags_all"], dict):
            effective_tags = after["tags_all"]
        elif isinstance(after.get("tags"), dict):
            effective_tags = after["tags"]
        else:
            effective_tags = {}

        raw_value = effective_tags.get(REQUIRED_TAG)
        if raw_value is None or (isinstance(raw_value, str) and not raw_value.strip()):
            address = entry.get("address") or "<unknown>"
            missing_addresses.append(address)

    return missing_addresses


@mcp.tool()
def check_plan(plan_path: str) -> dict[str, Any]:
    """Check a Terraform JSON plan file and return resource addresses missing `landlord_account_id`."""
    missing_addresses = find_missing_landlord_tags(plan_path)
    return {
        "required_tag": REQUIRED_TAG,
        "passed": len(missing_addresses) == 0,
        "missing_count": len(missing_addresses),
        "missing_addresses": missing_addresses,
    }


if __name__ == "__main__":
    mcp.run()
