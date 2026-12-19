<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# Real, trusted HTTPS for LAN-only services (Let's Encrypt DNS-01)

Self-signed certificates make every browser, phone and TV complain. A private CA means installing a root on every
device (impossible on some TVs). Instead: **publicly trusted Let's Encrypt certificates for names that only resolve
inside the house.**

## How

1. Own a domain whose DNS host has an API.
2. Pick an internal name per service, e.g. `nas.example.com`. **Don't publish it in public DNS** - add it only to your
   home DNS (Pi-hole / bind) pointing at the LAN address.
3. On one always-on box run `certbot` with the **DNS-01** challenge (HTTP-01 needs the service on the internet; DNS-01
   doesn't):

```bash
certbot certonly --manual --preferred-challenges dns \
  --manual-auth-hook '/etc/letsencrypt/dns-hook.sh auth' \
  --manual-cleanup-hook '/etc/letsencrypt/dns-hook.sh cleanup' \
  -n --agree-tos -m you@example.com --cert-name nas -d nas.example.com
```

4. `dns-hook.sh` (root, 700) reads the API key from a root-only env file, adds/deletes the
   `_acme-challenge.<name>` TXT record through your DNS provider's API, and **polls the provider's own nameserver**
   until the TXT is visible before returning.
5. A **deploy hook** (`/etc/letsencrypt/renewal-hooks/deploy/`) copies each renewed cert to its host and reloads the
   service. Where root is needed on the target, use a tiny wrapper script plus a NOPASSWD sudoers rule for that one
   script.

`certbot.timer` then renews everything every ~60 days without anyone remembering.

## Gotchas

- **Pi-hole v6 regenerates its custom hosts list** from `pihole.toml` - edit names with
  `pihole-FTL --config dns.hosts ...`, not the generated file, or they vanish on the next change.
- An HTTPS page can't embed plain-HTTP content (mixed content) - give the embedded service a cert too, or proxy it.
- Gitea/Jellyfin/Pi-hole each want certs in a different form (separate PEMs, combined PEM, PFX) - have the deploy
  hook produce all of them.
- Monitor expiry anyway; a silent hook failure is easy to miss.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
