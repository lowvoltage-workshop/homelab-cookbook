<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# Frigate shows "healthy" but records nothing

Symptom: no recordings for today - not even a folder for today's date - while the Frigate container is
`Up (healthy)` and the monitoring check is green.

The log is full of, for many cameras at once:

```
WARNING frigate.record.maintainer : Too many unprocessed recording segments in cache for <cam>.
This likely indicates an issue with the detect stream ...
```

**Cause:** Frigate's single recording-maintainer thread got stuck after a passing hiccup and never recovered; every
new segment is discarded from the cache. The "detect stream" wording is misleading.

## Rule out first (all were fine for us)

- Storage: mounted, free space, and a write test (`dd ... conv=fsync` inside the container) is fast.
- Camera streams: every stream in go2rtc has a producer.
- Detection: `/api/stats` shows ~5 fps per camera.

## Fix

```bash
docker restart <frigate-container>
```

(Restart, not update/reinstall.) Within a minute today's folder appears, files climb, the cache drains and the
warnings stop.

## Don't let it happen silently again

The usual check only reads "is the container running". Add a check that alerts on:

1. the "Too many unprocessed recording segments" warning appearing repeatedly in the last few hundred log lines, and
2. the age of the newest recording file (generous limits - motion-only recording has quiet gaps).

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
