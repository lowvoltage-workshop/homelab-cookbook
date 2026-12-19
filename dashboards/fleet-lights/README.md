<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# Fleet Lights - a traffic-light panel that checks machines are doing their job

A small always-on desktop panel: one light per machine, green / amber / red, with a pop-up when a colour changes.
It answers "is it up **and** is it doing its job?", and it is deliberately **independent** of the main monitoring -
a second opinion that still works when the monitoring server itself is the problem.

## Pieces

- **Agent:** one standard-library Python file that runs on Linux, macOS and Windows. It serves `/health` openly and
  `/status` behind a token header. `--learn` records a baseline from what is running *now*: listening ports, running
  services, scripts and dashboards in the process list. Afterwards anything missing from the baseline turns the
  light amber.
- **Hub:** polls each agent (or just pings devices that can't run one, like printers or weather hubs), keeps
  history, and serves a small web page to add and remove machines and set credentials.
- **Panel:** an always-on-top window showing the lights; colour is never the only signal (each light also has a
  word/shape), so it works for colour-blind users.

## Lessons

- **Retry before red.** Wi-Fi devices miss single pings; require several failed probes a few seconds apart.
- **Quiet hours must follow your power schedule** - machines that are parked overnight should show "asleep", not red.
- Keep the baseline editable: some services legitimately come and go.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
