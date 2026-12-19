<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# Whole-disk image backups of every Raspberry Pi to a NAS

Every Pi's SD card (or USB SSD) is imaged weekly to a Synology NAS, compressed with zstd, with a web page showing the
last good image per host. A dead SD card becomes "flash last week's image".

## Shape

- **Scheduler** on an always-on Pi: decides who is due, wakes parked machines first, and calls the NAS.
- **Executor on the NAS:** for each host, `ssh host 'sudo dd if=/dev/mmcblk0 bs=4M' | zstd -T2 > host/<date>.img.zst.part`,
  then rename `.part` to the final name only when complete, and prune old images.
- The NAS has its own SSH key that each Pi accepts for a single scoped `dd` command (sudoers rule for that command
  only). Keep that private key unreachable from the web.

## Lessons (each cost us a week of missing backups)

- **Timeouts must match on both sides.** The scheduler allowed 4 hours, the NAS executor still killed jobs at 90
  minutes - big hosts never finished. Keep the executor's timeout just *under* the scheduler's.
- **Clean up `.part` files.** A killed job never reached its own `rm`; 36 half-images filled 2.3 TB and then *every*
  backup failed with a misleading "could not create directory". Run the job in its own process group and prune stale
  `.part` files at the start of each run.
- **A file server for downloads must only serve images**, not the whole backup root (ours also exposed the NAS's
  private key until we noticed).
- **Gentle mode** for busy hosts: `nice`/`ionice` and fewer zstd threads.
- **Check that every host is in every list.** A host in the scheduler but missing from the executor's target list
  shows as "failed" or "never" for ever.
- A USB-SSD-booted Pi images its whole SSD (hundreds of GB of mostly empty space) - zstd shrinks it, but it takes
  hours; plan the window.
- Restores are only proven by restoring. Flash one image to a spare card now and then.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
