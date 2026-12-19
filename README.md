<img src="assets/btb-logo.png" alt="BlueTECHBureau" width="72" align="right">

# BlueTECHBureau Home Lab Cookbook

Recipes from running a home "fleet": Raspberry Pis, NAS boxes, Home Assistant, a fully local voice assistant, TV
screens and cameras - all built to keep working with the internet down. Each recipe is one problem we hit, what we
found, and what fixed it. Take what's useful.

## Jarvis - local voice assistant

| Recipe | What it fixes |
|---|---|
| [Overview](jarvis/) | The setup, and seven recipes below |
| [Fast speech-to-text on a Mac](jarvis/01-mlx-speech-to-text/) | 0.9 s per phrase, no phantom words from background hiss |
| [Volume 1 to 10 by voice](jarvis/02-volume-1-to-10/) | Reply plays at the new level |
| [Room off, except the Christmas lights](jarvis/03-room-off-except-christmas/) | "Bedroom off" turns off everything, answers instantly |
| ["Say it again" dead end](jarvis/04-say-it-again-fix/) | A retry after the LLM asks skips local commands |
| [Barge-in and a "heard you" ding](jarvis/05-lva-barge-in-and-ding/) | Interrupt long answers; confirmation sound |
| [Long-term memory](jarvis/06-long-term-memory/) | Recall by meaning; facts noticed without "remember" |
| [Local LLM prompt rules](jarvis/07-llm-prompt-rules/) | Stop a small model pretending it did something |

## Screens and sound

| Recipe | What it covers |
|---|---|
| [Seasonal TV screens with Concerto](signage/concerto-seasons-as-templates/) | Templates and schedules that change looks by themselves |
| [Multiroom music with Snapcast](audio/multiroom-bluetooth-snapcast/) | One Bluetooth source, every room in sync |

## Power, backups and updates

| Recipe | What it covers |
|---|---|
| [Night park](power/night-park/) | Shut machines down overnight, wake them on time |
| [UPS clean shutdown with NUT](power/ups-nut-shutdown/) | SNMP, no USB cable - and why a self-test isn't enough |
| [NAS coin-cell monitor](power/nas-coin-cell-monitor/) | Use the morning self-wake as the battery test |
| [Pi image backups to a NAS](backups/pi-sd-image-backups/) | Weekly whole-disk images, and the traps |
| [Weekly fleet updates](updates/weekly-fleet-updates/) | Unattended apt upgrades with scoped sudo |

## Network

| Recipe | What it covers |
|---|---|
| [Trusted HTTPS for LAN-only services](network/letsencrypt-dns01-lan/) | Let's Encrypt DNS-01 + deploy hooks |
| [Pi-hole lets ads through](network/pihole-secondary-dns-leak/) | The second DNS server was the leak |

## Cameras, weather and dashboards

| Recipe | What it covers |
|---|---|
| [Frigate records nothing](cameras/frigate-records-nothing/) | Healthy container, empty recordings |
| [Camera wall with go2rtc](cameras/go2rtc-camera-wall/) | One page of live tiles |
| [Ring tokens expire after 30 days](cameras/ring-token-refresh/) | Daily rotation, and the 406 trap |
| [Tempest weather, fully local](weather/tempest-local-grafana/) | UDP broadcast into InfluxDB/Grafana; battery alarms that work |
| [Home Assistant device pages](dashboards/home-assistant-device-pages/) | Zigbee tiles and a by-room status page |
| [Fleet Lights](dashboards/fleet-lights/) | Independent traffic-light panel |

## Smart home, robots and Pis

| Recipe | What it covers |
|---|---|
| [Tuya plugs, locally](smart-home/tuya-local-plugs/) | No cloud round-trip; keep them findable |
| [Vector robot keeper](robots/vector-wirepod-keeper/) | Docked and quiet on a schedule with wire-pod |
| [Raspberry Pi gotchas](pi-gotchas/) | Vanishing logs, vanishing static IPs, SSD boot |

## Credits, licences and trademarks

This cookbook contains only our own write-ups and code. It does **not** include anyone else's software, firmware,
models, voices, sounds or images - you install those yourself from their own projects, under their own licences.
Projects referred to include [Home Assistant](https://github.com/home-assistant/core),
[Linux Voice Assistant](https://github.com/OHF-Voice/linux-voice-assistant), [Whisper](https://github.com/openai/whisper),
[MLX Whisper](https://github.com/ml-explore/mlx-examples), [faster-whisper](https://github.com/SYSTRAN/faster-whisper),
[Silero VAD](https://github.com/snakers4/silero-vad), [Wyoming](https://github.com/OHF-Voice/wyoming),
[Ollama](https://github.com/ollama/ollama), [Piper](https://github.com/OHF-Voice/piper1-gpl),
[Concerto](https://github.com/concerto/concerto), [Snapcast](https://github.com/badaix/snapcast),
[Network UPS Tools](https://networkupstools.org/), [Certbot](https://github.com/certbot/certbot),
[Pi-hole](https://github.com/pi-hole/pi-hole), [BIND](https://www.isc.org/bind/),
[Frigate](https://github.com/blakeblackshear/frigate), [go2rtc](https://github.com/AlexxIT/go2rtc),
[ring-client-api](https://github.com/dgreif/ring), [tinytuya](https://github.com/jasonacox/tinytuya),
[wire-pod](https://github.com/kercre123/wire-pod), InfluxDB and Grafana. Patch scripts change files in your own copy
of a project; the patched files stay under that project's licence. Check the licence of any AI model or voice before
you use it.

"Jarvis" is just the nickname of our home assistant. This project is not affiliated with, endorsed by or connected to
Marvel, Disney, the Open Home Foundation, Apple, Amazon, Ring, Synology, Tuya, WeatherFlow, Digital Dream Labs,
Raspberry Pi Ltd, APC/Schneider Electric or any other company. All product names and trademarks belong to their
owners and are used only to say what the recipes work with.

---
© 2026 BlueTECHBureau · Pól Hayes. Released under the MIT licence - see [LICENSE](LICENSE).
