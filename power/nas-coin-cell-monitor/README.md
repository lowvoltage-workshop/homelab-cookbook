<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# Is the NAS clock battery dying? Use the morning wake as the test

A Synology's coin cell ("BIOS battery") keeps its real-time clock going while the box is fully off. Software can't
read its voltage - but if the NAS parks every night and wakes itself on a DSM power schedule, **the wake is the
battery test**: on time = healthy, creeping late = weakening, no-show = replace.

## How

- A small monitor on an always-on Pi probes each NAS (TCP 22 / 5000) every 45 s, notices the evening shutdown and the
  morning return, and records how late each wake was against the expected time.
- Read the **expected** wake time from your park scheduler's own log for that night, not a fixed time - otherwise a
  NAS that is deliberately woken later looks "211 minutes late".
- Alert (we use Nagios) only on late/missed wakes, with warnings off for "no data yet".

## Replacing the cell

- Common types: older 4-bay units **CR2032**, small 2-bay units **CR1220** - the type is printed on the cell.
- Healthy is ~3.0 V; replace below ~2.5 V.
- **After a swap, check the NAS clock.** Ours reset to 01/01/2000 and didn't correct itself because its time server
  was a cloud one; point DSM's NTP at a local time server and press *Update now*.
- A NAS that never parks (e.g. it records cameras 24/7) never exercises the cell - it only gets tested in a real
  power cut.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
