"""Acceptance-evidence labels for Factory weak/strong task pairs."""


def _acceptance(outcome, name):
    if not isinstance(outcome, dict) or not isinstance(
        outcome.get("acceptancePassed"), bool
    ):
        raise ValueError(f"{name} outcome is missing acceptance evidence")
    return outcome["acceptancePassed"]


def derive_capability_label(weak_outcome, strong_outcome):
    """Derive a capability label without treating process completion as success."""
    weak_passed = _acceptance(weak_outcome, "Weak")
    strong_passed = _acceptance(strong_outcome, "Strong")
    if weak_passed and strong_passed:
        return "weak_sufficient"
    if not weak_passed and strong_passed:
        return "strong_required"
    if not weak_passed and not strong_passed:
        return "neither_sufficient"
    raise ValueError(
        "Weak-pass/strong-fail outcome is anomalous and must be investigated"
    )
