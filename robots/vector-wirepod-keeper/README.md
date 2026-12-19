<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# Keeping a Vector robot docked and quiet on a schedule (wire-pod)

[wire-pod](https://github.com/kercre123/wire-pod) is a free, local replacement for the Vector robot's cloud server.
We run it on a Raspberry Pi, and a small "keeper" service on top of it keeps the robot on his charger and quiet at
night.

## The keeper

A Python service that talks to wire-pod's local SDK web API every 30 s:

- **Holds behaviour control** (`/api-sdk/assume_behavior_control?serial=...&priority=high`) so the robot stays
  docked instead of roaming.
- **Sets volume by time of day** (`/api-sdk/volume?serial=...&volume=0-4`): night = muted, morning = muted,
  afternoon/evening = normal.
- Re-asserts both after the robot reconnects.
- On stop, **releases control and restores volume**, so the robot goes back to normal behaviour.

## Gotchas

- Most settings endpoints answer **`done`**, not `success` (the connection test and behaviour-control calls do say
  `success`) - check for both.
- Holding behaviour control probably **suppresses the robot's own wake word**. Release control during the hours you
  want to talk to him.
- A robot off his charger goes to sleep and drops off Wi-Fi - don't page yourself hourly for it; alert on wire-pod
  itself, not on the robot.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
