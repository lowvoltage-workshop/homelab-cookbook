<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# "Pi-hole lets ads through" - check your SECOND DNS server

Symptom: adverts appear sometimes, not always. Pi-hole looks healthy and blocks test domains.

**Cause:** DHCP gives clients two DNS servers - Pi-hole first, a plain resolver (bind9) second. The second one did no
filtering at all, and clients use it whenever Pi-hole is slow. Ours was a Pi Zero on Wi-Fi, so "slow" was often.

## Fix: make the secondary block too (bind9 Response Policy Zone)

- A nightly script downloads **the same blocklists Pi-hole uses** and writes them as an RPZ zone file
  (`ad.example CNAME .` plus `*.ad.example CNAME .` for each domain = NXDOMAIN).
- In `named.conf.options`:

```
response-policy { zone "rpz.blocklist"; } break-dnssec yes qname-wait-recurse no;
```

- Add PASSTHRU rules for your own domain so internal names can never be caught.
- Validate with `named-checkconf` / `named-checkzone` and roll back automatically if either fails.

## Gotchas

1. **A big RPZ (~250k domains) takes seconds to load.** Testing right after `rndc reload` races it and everything still
   resolves - poll `rndc zonestatus rpz.blocklist` until `nodes:` is non-zero before testing.
2. BIND 9.20's `zonestatus` has no "loaded serial" line - don't grep for it.
3. `break-dnssec yes` is needed or DNSSEC-signed ad domains slip past for validating clients.
4. Pi-hole **privacy level 3** turns off the query log entirely - the dashboard shows nothing, which looks like "it's
   broken". Level 0 for a home network.
5. More lists help: the default list alone blocked ~3% of our queries; adding OISD Basic and the AdGuard DNS filter
   took it to ~15%.
6. Confirm with `journalctl -u named | grep rpz` - you'll see `rpz QNAME NXDOMAIN rewrite`.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
