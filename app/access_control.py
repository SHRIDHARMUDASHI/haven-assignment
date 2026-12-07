"""
B2, part 1 — implement can_access_screening_report().

Read README.md's domain model first. A ScreeningReport belongs to a Tenant, a Tenant belongs to
a Property, and a Property belongs to a LandlordAccount. A PropertyManager is scoped to exactly
one LandlordAccount.

Work out from that hierarchy which boundary actually gates access to a ScreeningReport.
"""
from app.models import PropertyManager, ScreeningReport, Property, Tenant


def can_access_screening_report(
    actor: PropertyManager,
    report: ScreeningReport,
    *,
    properties: list[Property],
    tenants: list[Tenant],
) -> bool:
    """
    actor: the PropertyManager requesting access
    report: the ScreeningReport they're trying to view
    properties: all known Property records
    tenants: all known Tenant records

    Return True if actor may view report, False otherwise. Fail closed — if anything needed to
    make this determination is missing (tenant not found, property not found), return False.
    """
    # Only Property Managers are covered by this rule; any other actor type is denied.
    if not isinstance(actor, PropertyManager) or not actor.landlord_account_id:
        return False
    if report is None:
        return False

    tenant = _find_unique(tenants, report.tenant_id)
    if tenant is None:
        return False

    prop = _find_unique(properties, tenant.property_id)
    if prop is None or not prop.landlord_account_id:
        return False

    # The landlord account is the boundary. A shared tenant or property ID never grants
    # access on its own; only the account that owns the property counts.
    return prop.landlord_account_id == actor.landlord_account_id


def _find_unique(records, record_id):
    """Return the one record whose id matches, or None if there are zero or several matches.

    Ambiguous data fails closed. Taking the first match would make the answer depend on list
    order.
    """
    if not record_id:
        return None
    matches = [r for r in records if r.id == record_id]
    return matches[0] if len(matches) == 1 else None

