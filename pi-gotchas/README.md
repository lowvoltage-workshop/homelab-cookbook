<img src="../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# Raspberry Pi gotchas that cost us hours

## 1. Every reboot wipes the logs

Raspberry Pi OS ships `/usr/lib/systemd/journald.conf.d/40-rpi-volatile-storage.conf` with `Storage=volatile` to spare
the SD card. The journal lives in RAM, so `journalctl -b -1` never exists and boot failures can't be explained.

- Misleading: `/var/log/journal` already exists, which normally means "persistent". Check the real setting with
  `systemd-analyze cat-config systemd/journald.conf`.
- Fix with a drop-in that sorts *after* the vendor one, e.g. `/etc/systemd/journald.conf.d/95-persistent.conf`:

```ini
[Journal]
Storage=persistent
SystemMaxUse=200M
SystemMaxFileSize=20M
MaxRetentionSec=6month
SyncIntervalSec=5m
```

  then `systemctl restart systemd-journald && journalctl --flush`. Never edit the `/usr/lib` file (updates replace it).
- Prove it by rebooting and reading `journalctl -b -1`.
- Remote syslog doesn't replace this: the earliest boot messages are sent before rsyslog is running.

## 2. An update wiped every static IP

An OS update moved NetworkManager to the netplan backend. Static profiles became **0-byte**
`/etc/netplan/90-NM-<uuid>.yaml` files, and after the next reboot every Pi came up on DHCP somewhere else - the whole
fleet "vanished".

- Check: `ls -la /etc/netplan` - zero-size `90-NM-*.yaml` files are the sign.
- Fix: create a fresh keyfile profile (`nmcli con add type ethernet ifname eth0 con-name static-eth0 ipv4.method manual
  ipv4.addresses ... ipv4.gateway ... ipv4.dns ... connection.autoconnect-priority 100`), confirm the file in
  `/etc/NetworkManager/system-connections/` is not empty, set the old profile `autoconnect no`.
- Belt and braces: also give every Pi a DHCP reservation for the same address.

## 3. Booting from a USB SSD

Worth it for Pis that write constantly (databases, logs) - not for the rest.

- **Pick the adapter carefully.** ASMedia ASM1153E-based USB-SATA adapters worked; a JMicron JMS578 one did not.
- **`rpi-clone` may leave the SSD's `cmdline.txt` pointing at the SD card's PARTUUID**, so it "boots from SSD" but
  mounts the SD's root. After cloning, mount the SSD and make `cmdline.txt` and `fstab` use the SSD's own PARTUUIDs.
- The first USB boot may need the SD card physically removed.
- Copy current data onto the SSD just before the switch so nothing is lost in between.

## 4. Small ones

- `ssh` from scripts: always `-o BatchMode=yes`, or a password prompt silently steals your terminal's input.
- Pi Zero W as DNS server works, but on Wi-Fi it gets slow under load - clients then fall back to the second DNS
  server (see [the Pi-hole recipe](../network/pihole-secondary-dns-leak/)).
- After a power cut, a lot of machines look "down" that are simply booting or on a schedule - wait a few minutes
  before diagnosing.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
