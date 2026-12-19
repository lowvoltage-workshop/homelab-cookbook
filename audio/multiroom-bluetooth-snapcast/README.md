<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# Multiroom music from any Bluetooth source, with Snapcast

We wanted "play it in one room, or everywhere, at the same volume" across several Linux speakers/screens. Our music
service only plays on its own certified speakers, so we use one of those as a **Bluetooth source** and fan its audio
out to every room with [Snapcast](https://github.com/badaix/snapcast).

```
music app/speaker --Bluetooth--> hub (Linux) --pw-record--> fifo --> snapserver --> snapclient in each room
```

## Build

1. **Hub:** a Linux box with Bluetooth and PipeWire. Give the adapter a friendly alias, hide it, and only allow
   pairing in a short window you open on purpose (a `bt-agent` with NoInputNoOutput that trusts the first pairer).
2. **Capture:** a user service runs `pw-record` on the Bluetooth input node and writes into a fifo
   (e.g. `/srv/snapfifo/music`).
3. **snapserver** reads the fifo as a stream (`source = pipe:///srv/snapfifo/music?name=Music`, FLAC codec).
4. **Rooms:** each speaker runs `snapclient` as a **user** service with `--player pulse` and its own sink, so it
   reaches the user's PipeWire (Debian's system snapclient runs as its own user and can't).

## Gotchas

- **WirePlumber auto-links the Bluetooth stream to the default speaker** (on our hub, a TV over HDMI) even with an
  input role set. Fix: a WirePlumber rule with `node.autoconnect = false` for `bluez_input.*`, plus a guard loop that
  removes any `bluez_input -> alsa_output` link it finds.
- Restarting WirePlumber can upset other audio users (our voice assistant) - restart them afterwards.
- **Keep the source silent in its own room:** set the source device's own volume to 0 while it streams; Bluetooth
  audio still reaches the hub. Pause it automatically if the Bluetooth link drops, so it can never fall back to
  playing out loud.
- **Reconnect at boot:** a oneshot service on the hub asks the source to reconnect (via your home automation) every
  30 s for up to 15 minutes after start-up.
- Report the link state (connected / not) to Home Assistant every 30 s with a changing attribute, so "stale" really
  means stale.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
