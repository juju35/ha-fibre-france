"""ARCEP fibre eligibility client and parser."""

from __future__ import annotations

from typing import Any

from .const import ARCEP_API_URL


def parse_fibre_payload(payload: dict[str, Any]) -> dict[str, Any]:
    """Normalize ARCEP fibre eligibility response."""
    operators = payload.get("operators") or []
    ftth_ops = [op for op in operators if str(op.get("tech", "")).upper() == "FTTH"]
    speeds = [int(op.get("max_down_mbps") or 0) for op in operators]
    stage = payload.get("deployment_stage") or ("deployed" if ftth_ops else "planned")
    status = "eligible" if ftth_ops else str(payload.get("status") or "not_eligible")
    return {
        "eligibility_status": status,
        "operators_count": len(ftth_ops),
        "max_speed_mbps": max(speeds, default=0),
        "deployment_stage": stage,
    }


async def fetch_fibre_status(session: Any, commune_code: str, ban_id: str = "") -> dict[str, Any]:
    """Fetch fibre eligibility for a French commune or BAN address ID."""
    import aiohttp

    params = {"ban_id": ban_id} if ban_id else {"code_commune": commune_code}
    async with session.get(ARCEP_API_URL, params=params, timeout=aiohttp.ClientTimeout(total=15)) as resp:
        resp.raise_for_status()
        payload = await resp.json()
    return parse_fibre_payload(payload)
