"""Pure helpers for the Snapmaker U1 camera keepalive. No Home Assistant imports.

The stock firmware writes /server/files/camera/monitor.jpg only after the
websocket-only JSON-RPC call camera.start_monitor. It turns the camera off
about 6 minutes after the last call, so it must be resent while printing.
"""

from __future__ import annotations

from typing import Any

START_MONITOR_METHOD = "camera.start_monitor"
START_MONITOR_PARAMS: dict[str, Any] = {"domain": "lan", "interval": 0}
ACTIVE_STATES = frozenset({"printing", "paused"})
KEEPALIVE_INTERVAL_S = 10


def build_start_monitor_request(request_id: int) -> dict[str, Any]:
    """Return the JSON-RPC body that starts the stock camera monitor."""
    return {
        "jsonrpc": "2.0",
        "id": request_id,
        "method": START_MONITOR_METHOD,
        "params": dict(START_MONITOR_PARAMS),
    }


def should_send_start(print_state: str | None, always_on: bool) -> bool:
    """Decide whether this poll cycle should send camera.start_monitor."""
    if always_on:
        return True
    return print_state in ACTIVE_STATES


def extract_print_state(query_result: dict[str, Any]) -> str | None:
    """Read print_stats.state from a /printer/objects/query response body."""
    try:
        return query_result["result"]["status"]["print_stats"]["state"]
    except (KeyError, TypeError):
        return None
