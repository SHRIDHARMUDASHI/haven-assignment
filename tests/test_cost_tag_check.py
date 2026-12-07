"""
B2, part 2 — implement the cost-tagging check.

Read fixtures/plan.json for the shape of a `terraform show -json` plan: a `resource_changes`
list, where each entry has a `type`, an `address`, and `change.after`.

Implement check_plan() so it:
- Looks at every resource whose `change.actions` includes "create" or "update". A replace
    shows up as ["delete", "create"], so it counts. Skip everything else: "no-op", "read" and
    a pure "delete".
- Only checks resources that can carry tags. An entry is taggable when `change.after` has a
    `tags` key (its value may be null or {}). An entry with no `tags` key, such as a lifecycle
    configuration, is not taggable and must not be flagged.
- Reads a resource's effective tags from `tags_all` when that key is present, and from `tags`
    otherwise (provider default_tags only show up in `tags_all`).
- Fails (returns a non-zero exit code) if the effective tags are missing `landlord_account_id`
    or it is blank. That tag identifies the real billing unit, per README.md's domain model —
    not whatever tag the resource happens to already carry.
- Is idempotent: running this twice against the same plan file produces the same result,
    with no duplicate output and no flipped pass/fail.
- Prints which specific resource address(es) are missing the tag.

Run manually: python scripts/cost_tag_check.py fixtures/plan.json
"""
import json
import sys
from pathlib import Path


def check_plan(plan_path: str) -> int:
    """
    Returns an exit code: 0 if every taggable resource being created/changed has a non-blank
    `landlord_account_id`, non-zero otherwise.
    """
    plan_data = json.loads(Path(plan_path).read_text(encoding="utf-8"))
    resource_changes = plan_data.get("resource_changes") or []

    missing: list[str] = []

    for resource in resource_changes:
        change = resource.get("change") or {}
        actions = set(change.get("actions") or [])

        if not (actions & {"create", "update"}):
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

        raw_value = effective_tags.get("landlord_account_id")
        if raw_value is None or (isinstance(raw_value, str) and not raw_value.strip()):
            address = resource.get("address") or "<unknown>"
            missing.append(address)

    if missing:
        print("Missing required tag 'landlord_account_id' on:")
        for address in missing:
            print(f"  - {address}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(check_plan(sys.argv[1]))
