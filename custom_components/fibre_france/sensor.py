"""Sensors of Fibre France."""

from __future__ import annotations

from typing import Any

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
    SensorStateClass,
)
from homeassistant.const import PERCENTAGE, EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import ATTRIBUTION, DOMAIN
from .coordinator import FibreConfigEntry, FibreCoordinator

PARALLEL_UPDATES = 0

SENSORS: tuple[SensorEntityDescription, ...] = (
    SensorEntityDescription(
        key="ftth_coverage",
        translation_key="ftth_coverage",
        native_unit_of_measurement=PERCENTAGE,
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SensorEntityDescription(
        key="ftth_premises",
        translation_key="ftth_premises",
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SensorEntityDescription(
        key="premises",
        translation_key="premises",
        state_class=SensorStateClass.MEASUREMENT,
    ),
    SensorEntityDescription(
        key="data_date",
        translation_key="data_date",
        device_class=SensorDeviceClass.DATE,
        entity_category=EntityCategory.DIAGNOSTIC,
    ),
)


async def async_setup_entry(
    hass: HomeAssistant, entry: FibreConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    async_add_entities(FibreSensor(entry.runtime_data, description) for description in SENSORS)


class FibreSensor(CoordinatorEntity[FibreCoordinator], SensorEntity):
    """One figure of the last answer."""

    _attr_attribution = ATTRIBUTION
    _attr_has_entity_name = True

    def __init__(self, coordinator: FibreCoordinator, description: SensorEntityDescription) -> None:
        super().__init__(coordinator)
        entry = coordinator.config_entry
        self.entity_description = description
        self._attr_unique_id = f"{entry.entry_id}_{description.key}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name=entry.title,
            entry_type=DeviceEntryType.SERVICE,
        )

    @property
    def native_value(self) -> Any:
        return self.coordinator.data.get(self.entity_description.key)
