"""Sensor platform for Fibre France."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from homeassistant.components.sensor import SensorEntity, SensorEntityDescription, SensorStateClass
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import UnitOfDataRate
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import FibreCoordinator


@dataclass(frozen=True, kw_only=True)
class FibreSensorDescription(SensorEntityDescription):
    """Describes a Fibre France sensor."""


SENSORS: tuple[FibreSensorDescription, ...] = (
    FibreSensorDescription(key="eligibility_status", translation_key="eligibility_status"),
    FibreSensorDescription(
        key="operators_count",
        translation_key="operators_count",
        state_class=SensorStateClass.MEASUREMENT,
    ),
    FibreSensorDescription(
        key="max_speed_mbps",
        translation_key="max_speed_mbps",
        native_unit_of_measurement=UnitOfDataRate.MEGABITS_PER_SECOND,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    FibreSensorDescription(key="deployment_stage", translation_key="deployment_stage"),
)


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback) -> None:
    coordinator: FibreCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(FibreSensor(coordinator, entry.entry_id, desc) for desc in SENSORS)


class FibreSensor(CoordinatorEntity[FibreCoordinator], SensorEntity):
    """Fibre deployment sensor."""

    _attr_has_entity_name = True
    entity_description: FibreSensorDescription

    def __init__(self, coordinator: FibreCoordinator, entry_id: str, description: FibreSensorDescription) -> None:
        super().__init__(coordinator)
        self.entity_description = description
        self._attr_unique_id = f"{entry_id}_{description.key}"

    @property
    def native_value(self) -> Any:
        return (self.coordinator.data or {}).get(self.entity_description.key)
