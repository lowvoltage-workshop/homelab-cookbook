<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# Ring cameras in go2rtc stop after 30 days

Ring tiles on our camera wall died exactly a month after setup. Ring's refresh token has a **fixed 30-day life**, and
go2rtc (1.9.x) uses the token it was given but never swaps it for a new one.

## Fix: rotate the token daily with the maintained library

- A daily job uses [ring-client-api](https://github.com/dgreif/ring) (the same library most Ring integrations use) to
  exchange the current refresh token for a fresh one, then writes the new token into go2rtc's config and restarts
  go2rtc.
- Keep the token file root-only; never log it.
- Alert if the rotation fails two days running - you still have weeks before the token lapses.

## The trap that makes it worse

When the token lapsed, go2rtc retried Ring's sign-in **hundreds of times a minute**. Ring then rejected *every*
hand-written sign-in request from our address with **HTTP 406**, whatever the credentials - only the library itself
still got through.

- If Ring streams stop, **remove them from go2rtc straight away** so it stops hammering Ring.
- Don't experiment with your own HTTP calls to Ring's auth endpoint; use the library.
- Ring has no local stream - these cameras only work while the internet does.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
