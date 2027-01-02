"""Setup, sensors, config flow and diagnostics, with the service mocked."""

import json

import pytest
from homeassistant.config_entries import SOURCE_USER, ConfigEntryState
from homeassistant.data_entry_flow import FlowResultType
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.fibre_france.client import parse_coverage
from custom_components.fibre_france.const import API_URL, CONF_COMMUNE, DOMAIN
from custom_components.fibre_france.diagnostics import async_get_config_entry_diagnostics

URL = f"{API_URL}75056"
ANSWER = {
    "code_insee": "75056",
    "commune": "Paris",
    "departement": "75",
    "locaux": 1000,
    "technologies": {"ftth": {"eligibles": 975, "couverture": 97.5}},
    "millesime": "2026-09-30",
}


async def _setup(hass, state=ConfigEntryState.LOADED) -> MockConfigEntry:
    entry = MockConfigEntry(domain=DOMAIN, title="Paris", data={CONF_COMMUNE: "75056"})
    entry.add_to_hass(hass)
    await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    assert entry.state is state
    return entry


async def test_sensors(hass, aioclient_mock) -> None:
    aioclient_mock.get(URL, json=ANSWER)
    await _setup(hass)
    assert hass.states.get("sensor.paris_fibre_coverage").state == "97.5"
    assert hass.states.get("sensor.paris_premises_with_fibre").state == "975"
    assert hass.states.get("sensor.paris_premises").state == "1000"
    assert hass.states.get("sensor.paris_date_of_the_data").state == "2026-09-30"


@pytest.mark.parametrize("answer", [{"status": 429}, {"text": "<html>"}, {"json": {"commune": "Paris"}}])
async def test_a_bad_answer_is_retried(hass, aioclient_mock, answer) -> None:
    aioclient_mock.get(URL, **answer)
    await _setup(hass, ConfigEntryState.SETUP_RETRY)


async def test_flow(hass, aioclient_mock) -> None:
    aioclient_mock.get(URL, json=ANSWER)
    aioclient_mock.get(f"{API_URL}2A999", status=404)
    aioclient_mock.get(f"{API_URL}35000", status=500)
    result = await hass.config_entries.flow.async_init(DOMAIN, context={"source": SOURCE_USER})

    async def submit(code):
        return await hass.config_entries.flow.async_configure(result["flow_id"], {CONF_COMMUNE: code})

    assert (await submit("../.."))["errors"] == {CONF_COMMUNE: "invalid_commune"}
    assert (await submit("2a999"))["errors"] == {CONF_COMMUNE: "unknown_commune"}
    assert (await submit("35000"))["errors"] == {"base": "cannot_connect"}
    created = await submit(" 75056 ")
    assert created["type"] is FlowResultType.CREATE_ENTRY
    assert (created["title"], created["data"]) == ("Paris", {CONF_COMMUNE: "75056"})


async def test_diagnostics_do_not_tell_the_town(hass, aioclient_mock) -> None:
    aioclient_mock.get(URL, json=ANSWER)
    found = json.dumps(await async_get_config_entry_diagnostics(hass, await _setup(hass)))
    assert "97.5" in found
    assert "Paris" not in found
    assert "75056" not in found


@pytest.mark.parametrize("value", ["nan", "inf", -1, 101])
def test_an_impossible_share_leaves_the_counts(value) -> None:
    found = parse_coverage(ANSWER | {"technologies": {"ftth": {"eligibles": 10, "couverture": value}}})
    assert found["ftth_coverage"] is None
    assert found["ftth_premises"] == 10
