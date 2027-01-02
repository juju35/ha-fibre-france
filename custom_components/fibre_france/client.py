"""Client of the fixed internet coverage of the towns, from the open data of the Arcep."""

from __future__ import annotations

import json
from datetime import date
from typing import Any

import aiohttp

from .const import API_URL, MAX_BYTES, TIMEOUT


class ApiError(Exception):
    """The service did not answer, or not with what was expected."""


class UnknownCommune(ApiError):
    """No town has this code."""


def parse_coverage(payload: Any) -> dict[str, Any]:
    """The fibre of a town: the premises it reaches, and their share."""
    try:
        fibre = payload["technologies"]["ftth"]
        coverage: float | None = float(fibre["couverture"])
        # A share that cannot be is not shown; the counts beside it still are.
        if not 0 <= coverage <= 100:
            coverage = None
        return {
            "name": str(payload["commune"]),
            "premises": int(payload["locaux"]),
            "ftth_premises": int(fibre["eligibles"]),
            "ftth_coverage": coverage,
            "data_date": date.fromisoformat(payload["millesime"]),
        }
    except (KeyError, TypeError, ValueError, OverflowError) as err:
        raise ApiError("Unexpected answer") from err


async def fetch_coverage(session: aiohttp.ClientSession, commune: str) -> dict[str, Any]:
    """The coverage of a town, by its INSEE code."""
    try:
        async with session.get(f"{API_URL}{commune}", timeout=aiohttp.ClientTimeout(total=TIMEOUT)) as resp:
            if resp.status in (400, 404):
                raise UnknownCommune(commune)
            resp.raise_for_status()
            body = bytearray()
            async for chunk in resp.content.iter_chunked(65536):
                body += chunk
                if len(body) > MAX_BYTES:
                    raise ApiError("The answer is too large")
            return parse_coverage(json.loads(body))
    except (aiohttp.ClientError, TimeoutError, ValueError) as err:
        raise ApiError(f"{type(err).__name__} from the service") from err
