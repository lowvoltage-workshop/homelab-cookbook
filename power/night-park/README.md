<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# Night park - shut the home lab down overnight and wake it on time

A rack of Raspberry Pis and NAS boxes uses power all night for nothing. The "park" shuts chosen machines down
cleanly at night (and some during the day when idle) and brings them back in the morning.

## How each kind of machine parks and wakes

| Machine | Park | Wake |
|---|---|---|
| Raspberry Pi on a smart plug | `ssh ... sudo poweroff`, wait for it to stop answering, then switch the plug off | plug on |
| Several Pis on one power strip | park every member, **then** cut the strip once | strip on |
| Synology NAS | DSM API shutdown | DSM's own RTC **power schedule** (set at park time) |
| PC | shutdown | Wake-on-LAN |

A small scheduler (Python, runs every minute on an always-on Pi) holds the config: per host the plug, park time,
wake time, "never park" and "skip tonight" flags. A web page shows today's plan and lets you keep a host on tonight.

## Lessons

- **Never cut power under a running job.** Before parking a NAS, check for backup "RUNNING" marker files (jobs write
  one at start, a trap removes it at the end) - queued jobs count too.
- **A host that comes back by itself must be parked again.** Don't mark "parked" once and forget it; re-check.
- **A strip watchdog must not cycle the whole strip for one broken box.** Mark known-broken members
  `watchdog_skip`, and count a member as down only after 3 failed probes ~10 s apart (Wi-Fi drops single pings).
- **Read the plug back** after switching it - we had a relay that reported off but never dropped.
- **Monitoring must follow the park:** give your alerting "quiet hours" that match, or every morning starts red.
- **Diff before deploying** if more than one person or tool edits the live scheduler.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
