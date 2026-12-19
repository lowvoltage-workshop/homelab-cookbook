<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# Tuya smart plugs controlled locally (no cloud round-trip)

Cheap Tuya-based plugs normally go through the maker's cloud. With each plug's **local key** they can be controlled
directly over the LAN from Home Assistant - faster, and they keep working when the internet doesn't.

## Steps

1. Pair the plugs in the maker's app as normal.
2. Get each plug's device ID and local key - e.g. with [tinytuya](https://github.com/jasonacox/tinytuya)'s wizard and
   a free Tuya developer account linked to your app account. Store the keys somewhere private.
3. In Home Assistant use a local Tuya integration (we use the LocalTuya custom integration) with the plug's IP, ID,
   key and protocol version (often 3.3).

## Keep them findable

- **Give every plug a DHCP reservation** at the IP Home Assistant uses. Plugs that move address are the number one
  cause of "unavailable".
- When a plug shows unavailable: check whether it is sending anything at all on the network before changing config -
  often it is simply unplugged or off Wi-Fi.
- If two plugs swap addresses, fix the host in the integration's options rather than deleting and re-adding the
  device, so entity names and automations survive.
- Re-pairing a plug in the app **changes its local key** - re-read keys after any re-pair.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
