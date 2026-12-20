"""Snapmaker U1 camera keepalive and snapshot camera for Home Assistant."""

from __future__ import annotations

import asyncio
import logging
from typing import Any

import aiohttp
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_HOST, Platform
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .const import CONF_ALWAYS_ON, DOMAIN
from .protocol import (
    KEEPALIVE_INTERVAL_S,
    build_start_monitor_request,
    extract_print_state,
    should_send_start,
)

_LOGGER = logging.getLogger(__name__)
PLATFORMS = [Platform.CAMERA]


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up the camera and start the keepalive loop."""
    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = entry
    entry.async_create_background_task(
        hass, _keepalive_loop(hass, entry), f"{DOMAIN}_keepalive"
    )
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload the camera platform; the background keepalive is cancelled by HA."""
    hass.data.get(DOMAIN, {}).pop(entry.entry_id, None)
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)


async def _keepalive_loop(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Poll print state and resend camera.start_monitor while it is needed."""
    host = entry.data[CONF_HOST]
    session = async_get_clientsession(hass)
    request_id = 0
    active: bool | None = None
    while True:
        try:
            state = await _print_state(session, host)
            needed = should_send_start(state, entry.options.get(CONF_ALWAYS_ON, False))
            if needed:
                request_id += 1
                await _send_start_monitor(session, host, request_id)
            if needed != active:
                _LOGGER.debug("U1 camera keepalive %s (state=%s)", "on" if needed else "idle", state)
            active = needed
        except (aiohttp.ClientError, asyncio.TimeoutError, ValueError) as err:
            # Printer off or rebooting: keep trying.
            _LOGGER.debug("U1 keepalive error: %s", err)
        await asyncio.sleep(KEEPALIVE_INTERVAL_S)


async def _print_state(session: aiohttp.ClientSession, host: str) -> str | None:
    url = f"http://{host}/printer/objects/query?print_stats=state"
    async with session.get(url, timeout=aiohttp.ClientTimeout(total=5)) as resp:
        resp.raise_for_status()
        body: dict[str, Any] = await resp.json()
    return extract_print_state(body)


async def _send_start_monitor(session: aiohttp.ClientSession, host: str, request_id: int) -> None:
    # Websocket-only method: HTTP /server/jsonrpc answers "Method not found".
    async with session.ws_connect(f"ws://{host}/websocket", timeout=5) as ws:
        await ws.send_json(build_start_monitor_request(request_id))
