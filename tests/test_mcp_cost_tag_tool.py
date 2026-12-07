import json
from pathlib import Path

from mcp_server.server import check_plan


def test_check_plan_returns_missing_addresses(tmp_path: Path) -> None:
    plan_payload = {
        "resource_changes": [
            {
                "address": "aws_instance.missing_landlord",
                "type": "aws_instance",
                "change": {
                    "actions": ["create"],
                    "after": {
                        "tags": {"tenant_id": "ten-001", "Environment": "dev"},
                    },
                },
            },
            {
                "address": "aws_s3_bucket.valid_via_tags_all",
                "type": "aws_s3_bucket",
                "change": {
                    "actions": ["update"],
                    "after": {
                        "tags": {},
                        "tags_all": {"landlord_account_id": "la-001"},
                    },
                },
            },
            {
                "address": "aws_s3_bucket_lifecycle_configuration.no_tags_key",
                "type": "aws_s3_bucket_lifecycle_configuration",
                "change": {
                    "actions": ["create"],
                    "after": {"bucket": "my-bucket"},
                },
            },
            {
                "address": "aws_instance.deleted_without_tag",
                "type": "aws_instance",
                "change": {
                    "actions": ["delete"],
                    "after": None,
                },
            },
        ]
    }

    plan_file = tmp_path / "plan.json"
    plan_file.write_text(json.dumps(plan_payload), encoding="utf-8")

    result = check_plan(str(plan_file))

    assert result["passed"] is False
    assert result["required_tag"] == "landlord_account_id"
    assert result["missing_addresses"] == ["aws_instance.missing_landlord"]
