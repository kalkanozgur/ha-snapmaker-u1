# Snapmaker U1 camera (Home Assistant custom integration)

Keeps the Snapmaker U1's stock camera frame (`monitor.jpg`) fresh and exposes it as a Home Assistant camera entity. The stock firmware turns the camera off about 6 minutes after the last `camera.start_monitor` call, so the integration resends it every 10 s while a print is running or paused.

Türkçe: [README.tr.md](README.tr.md)

| Field | Value |
|---|---|
| Status | Prototype |
| Modules | software (Home Assistant custom integration) |
| Started | 2026-12-20 |

## Features
- Config flow: enter the printer host (IP or name). No API key.
- Camera entity (snapshot from `/server/files/camera/monitor.jpg`).
- Keepalive: `camera.start_monitor` over Moonraker websocket while `print_stats.state` is `printing` or `paused`.
- Options: "Keep camera on even when not printing" (default off).
- Example dashboard card: `examples/dashboard-card.yaml`. It uses the Moonraker integration entities plus this camera. The emergency stop is intentionally left out, because it cuts all printer power.

## Folder structure
```
snapmaker-u1/
├─ custom_components/snapmaker_u1/   integration (config_flow, camera, keepalive in __init__, protocol)
├─ examples/dashboard-card.yaml      example Lovelace card
├─ tests/test_protocol.py            unit tests (no network, no Home Assistant needed)
├─ docs/                             requirements, devlog, decisions
└─ hacs.json, manifest.json          HACS-compatible layout
```

## Quick start
1. HACS: add `https://github.com/kalkanozgur/ha-snapmaker-u1` as a custom repository (type: Integration), or copy `custom_components/snapmaker_u1` to `<config>/custom_components/` by hand.
2. Restart Home Assistant. Only restart when no print is running or after you have confirmed it is safe.
3. Settings > Devices & services > Add integration > Snapmaker U1. Enter the host.
4. Tests: `python -m unittest discover -s tests -v`

## Limits
- Moonraker and the U1 must be reachable from Home Assistant. Port 80 (`/websocket`) and 80 (HTTP query) are used.
- Verified against stock firmware 1.4.1 only. Other firmware may differ.
- The camera is a snapshot (about 10 s), not a live stream.

## AI agent handoff
See `HANDOFF.md` for current state and next steps. Rules live in `CLAUDE.md`.
