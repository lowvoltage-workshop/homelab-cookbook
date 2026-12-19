<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# UPS-triggered clean shutdown with NUT over SNMP

[Network UPS Tools](https://networkupstools.org/) on one always-on Pi reads an APC Smart-UPS through its network
management card (SNMP), and tells the other machines to shut down cleanly when the battery runs low. No USB cable.

## Config on the NUT server (`/etc/nut/`)

```ini
# ups.conf
[apc]
  driver = snmp-ups
  port = <ups-card-ip>
  community = public
  snmp_version = v2c
  mibs = apcc
  pollfreq = 30
  snmp_retries = 5     # see gotcha 1
  snmp_timeout = 3
```

- `nut.conf`: `MODE=netserver`
- `upsd.conf`: `LISTEN 127.0.0.1 3493` and `LISTEN <server-ip> 3493`
- `upsd.users`: one `upsmon primary` user for the server, one `upsmon secondary` user for clients
  (generate the passwords, keep them out of git)
- Clients: `MONITOR apc@<server-ip> 1 <secondary-user> <password> secondary`

Check with `upsc apc@localhost` - you want `ups.status: OL`, battery charge and runtime.

## Gotchas

1. **snmp-ups gives up for good if its very first SNMP packet is lost** ("mibs value did not match"). SNMP is UDP;
   `snmp_retries = 5` and `snmp_timeout = 3` let it survive a dropped packet.
2. **Monitor-only server:** if the NUT server isn't itself on the UPS, use power value `0` *and* `MINSUPPLIES 0`,
   otherwise upsmon exits with "insufficient power configured".
3. **A passing UPS self-test does not prove runtime.** Ours passed every fortnight, then lasted 26 seconds in a real
   power cut. Test by pulling mains with non-critical load, or replace batteries on age (3-5 years).
4. A second-hand network card keeps its old owner's static IP on a foreign subnet - sniff ARP for the APC MAC prefix
   (`00:c0:b7`) to find it.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
