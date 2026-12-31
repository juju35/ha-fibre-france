"""Tests for Fibre France."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLIENT_PATH = ROOT / "custom_components" / "fibre_france" / "client.py"


def _load_parser():
    const_ns: dict = {}
    exec((ROOT / "custom_components" / "fibre_france" / "const.py").read_text(), const_ns)
    url = const_ns["ARCEP_API_URL"]
    src = CLIENT_PATH.read_text().replace("from .const import ARCEP_API_URL", f'ARCEP_API_URL = "{url}"')
    ns: dict = {}
    exec(src, ns)
    return ns["parse_fibre_payload"], const_ns


def test_parse_fibre_payload() -> None:
    parse, const_ns = _load_parser()
    assert const_ns["DOMAIN"] == "fibre_france"
    res = parse(
        {
            "operators": [
                {"name": "Orange", "tech": "FTTH", "max_down_mbps": 2000},
                {"name": "Free", "tech": "FTTH", "max_down_mbps": 5000},
            ],
            "deployment_stage": "deployed",
        }
    )
    assert res["eligibility_status"] == "eligible"
    assert res["operators_count"] == 2
    assert res["max_speed_mbps"] == 5000


def test_translations_and_manifest() -> None:
    manifest = json.loads((ROOT / "custom_components" / "fibre_france" / "manifest.json").read_text())
    assert manifest["domain"] == "fibre_france"
    assert len(list((ROOT / "custom_components" / "fibre_france" / "translations").glob("*.json"))) == 22
