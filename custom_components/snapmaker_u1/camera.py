"""Snapshot camera for the U1 stock monitor.jpg."""

from __future__ import annotations

import aiohttp
from homeassistant.components.camera import Camera
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_HOST
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import SNAPSHOT_PATH


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    async_add_entities([SnapmakerU1Camera(hass, entry)])


class SnapmakerU1Camera(Camera):
    """Shows the latest frame the printer wrote to monitor.jpg."""

    _attr_has_entity_name = True
    _attr_name = "Camera"
    _attr_content_type = "image/jpeg"

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        super().__init__()
        self._hass = hass
        self._host = entry.data[CONF_HOST]
        self._attr_unique_id = f"{entry.entry_id}_camera"

    async def async_camera_image(
        self, width: int | None = None, height: int | None = None
    ) -> bytes | None:
        session = async_get_clientsession(self._hass)
        try:
            async with session.get(
                f"http://{self._host}{SNAPSHOT_PATH}",
                timeout=aiohttp.ClientTimeout(total=5),
            ) as resp:
                if resp.status != 200:
                    return None
                return await resp.read()
        except (aiohttp.ClientError, TimeoutError):
            return None
