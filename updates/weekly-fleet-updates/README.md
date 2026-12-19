<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# Weekly unattended updates for a fleet of Raspberry Pis

One always-on Pi updates and reboots every other Pi each Sunday night, an hour before the weekly backups. If an
update breaks something, last week's backup image is the rollback.

## On each Pi

`/usr/local/sbin/fleet-self-update.sh` (root:root, mode 700):

```bash
#!/bin/bash
[ "$1" = test ] && { echo "reachable on $(hostname)"; exit 0; }
export DEBIAN_FRONTEND=noninteractive
{ apt-get update && apt-get -y -o Dpkg::Options::=--force-confdef -o Dpkg::Options::=--force-confold full-upgrade \
  && apt-get -y autoremove --purge && apt-get clean; } >> /var/log/fleet-update.log 2>&1
shutdown -r +1
```

`/etc/sudoers.d/fleet-update` (check it with `visudo -c` before installing):

```
youruser ALL=(root) NOPASSWD: /usr/local/sbin/fleet-self-update.sh
```

So the manager's SSH key can run *only* this script as root - no general passwordless sudo.

## On the manager

- A loop over the target list: `ssh -o BatchMode=yes host sudo /usr/local/sbin/fleet-self-update.sh`, in parallel,
  then itself last. `... test` does a dry run that just proves each host is reachable.
- A small web page with the schedule, last result per host and a "run now" button. Exactly **one** trigger - remove
  any old cron entry when you move scheduling into the app, or it runs twice.
- **Apps outside apt drift silently** (binaries installed from GitHub, containers). A separate check compares each
  app's installed version with its latest release and flags it on the page.

## Lessons

- `--force-confold` keeps your edited config files; read the log for `.dpkg-dist` files afterwards.
- **A big OS upgrade can change networking.** One update moved NetworkManager to netplan and wiped static IPs
  fleet-wide (see [Pi gotchas](../../pi-gotchas/)).
- Update before backup, not after: a fresh image of a box that boots is the best rollback.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
