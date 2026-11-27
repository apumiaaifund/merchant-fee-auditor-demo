from __future__ import annotations

from src.mcp_server import audit_merchant_fees


def test_deep_fee() -> None:
    r = audit_merchant_fees(4500000, 345, 235, 14900)
    assert r["annual_recovery_cents"] == 772800
