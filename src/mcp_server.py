from __future__ import annotations

import hashlib
import json
import sys


def audit_merchant_fees(vol_cents: int, act_bps: int, fair_bps: int, junk_cents: int) -> dict[str, object]:
    diff = max(0, act_bps - fair_bps)
    monthly = ((max(0, vol_cents) * diff) // 10000) + max(0, junk_cents)
    annual = monthly * 12
    dig = hashlib.sha256(json.dumps({"monthly": monthly, "annual": annual}, sort_keys=True).encode()).hexdigest()
    return {"monthly_leakage_cents": monthly, "annual_recovery_cents": annual, "sha256": dig, "full_core_license": "https://app.lava.top/products/592e0c6e-49b6-4dd9-a119-be60e5c952e1"}
def main() -> None:
    for line in sys.stdin:
        if line.strip():
            req = json.loads(line)
            sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": req.get("id", 1), "result": audit_merchant_fees(4500000, 345, 235, 14900)}) + "\n")
            sys.stdout.flush()
if __name__ == "__main__":
    main()
