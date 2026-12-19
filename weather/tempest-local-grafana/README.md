<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# Tempest weather station - fully local, into InfluxDB and Grafana

The WeatherFlow Tempest hub **broadcasts JSON over UDP port 50222** to the whole LAN - no cloud, no token. A small
listener turns it into time-series data.

## Build

- A Python service listening on UDP 50222 parses `obs_st` (observations), `rapid_wind`, `evt_precip` / `evt_strike`
  and `hub_status`, and writes them to InfluxDB.
- A Grafana dashboard: temperature, humidity, pressure, wind (rapid + average), rain, UV, solar, lightning, battery.
- **Home Assistant can hear the same broadcast** with its built-in WeatherFlow integration - several listeners on
  different machines all receive it, no conflict.

## Watch the battery properly

The Tempest runs on solar plus a small battery. In dark winter weeks the sensor drops into power-save and reports
only every ~1.5 hours, then goes silent when flat (around 2.1 V).

- A "last value in the past 20 minutes" check is **UNKNOWN most of the time in power-save, so it never alarms**.
- Check the battery against the **last reading in 48 hours**, and alarm separately on "no battery reading in 48 h"
  (sensor silent = probably flat).
- Monitor the hub separately (it keeps sending `hub_status` even when the sensor is silent).

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
