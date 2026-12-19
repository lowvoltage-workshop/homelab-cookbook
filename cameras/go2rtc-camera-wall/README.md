<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# A camera wall page with go2rtc

[go2rtc](https://github.com/AlexxIT/go2rtc) on a Pi gathers every camera (local RTSP cameras and cloud doorbells) into
one place. A tiny Python web page shows a live-refreshing snapshot tile per camera; click a tile for the live
WebRTC view.

## Pieces

- **go2rtc** as a systemd service: API on `:1984`, WebRTC on `:8555` with an **explicit LAN candidate**
  (`webrtc: candidates: [<pi-ip>:8555]`) or phones on Wi-Fi may fail to connect.
- **Wall page:** reads `GET /api/streams` as the single list of cameras (add a camera to go2rtc and it appears),
  and uses `/api/frame.jpeg?src=<name>` for tiles and `/stream.html?src=<name>` for the live view.
- Adding a local camera without editing files:

```bash
curl -X PUT 'http://127.0.0.1:1984/api/streams?name=front&src=rtsp://<user>:<password>@<camera-ip>:554/<path>'
```

## Gotchas

- **Mixed content:** an HTTPS page can't show go2rtc's plain-HTTP frames. Serve the wall over HTTP on the LAN, or put
  go2rtc behind the same HTTPS name.
- Many budget cameras ship with **local RTSP switched off**; it's usually a setting in the maker's app. Don't install
  camera firmware updates blindly - on some brands they remove local RTSP.
- Show a clear "no signal" badge when a stream has no producer, rather than a frozen last frame.
- If Frigate records the same cameras, feed it from go2rtc's restream (`rtsp://<pi-ip>:8554/<name>`) so each camera
  has only one connection - cheap cameras often allow only one or two.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
