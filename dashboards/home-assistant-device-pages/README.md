<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# Simple status pages for every Home Assistant device

Two small, dependency-light Python web pages that read Home Assistant live and need no per-device setup - new devices
appear on their own:

- **Zigbee devices:** one tile per Zigbee2MQTT device - name, maker, model, room, battery bar, link quality and
  whatever it measures (motion, light level, contact, temperature).
- **Smart home by room:** every real device grouped by room - lights, plugs, heating, motion with "last movement",
  doors and windows, temperatures, low batteries - with summary chips at the top.

## How they read Home Assistant

- **REST** `GET /api/states` (with a long-lived access token) for current values.
- **WebSocket** `config/area_registry/list`, `config/device_registry/list`, `config/entity_registry/list` for names,
  rooms and models, and to drop disabled entities.
- Refresh every 30 s; the page is plain HTML + a little JavaScript.

## Filtering the noise (the important part)

A raw entity list is mostly settings, not devices. Drop:

- disabled entities and those with `entity_category` of `config` or `diagnostic`;
- "switches" that are really camera or appliance settings (IR light, audio, motion-detection toggles) - filter by the
  integration that owns them;
- keep real plugs and lights.

That took our list from ~136 raw switches and sensors to ~70 real devices.

## Gotchas

- Don't `%`-format an HTML template that contains CSS (`height:100%}` breaks Python's formatting) - use
  `string.Template` or `.replace()`.
- Strip whitespace/CR from the token file; a stray `\r` makes the Authorization header invalid.
- On Debian 12/13 install `python3-websockets` from apt rather than pip.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
