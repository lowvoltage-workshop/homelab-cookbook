<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# Seasonal TV screens with Concerto - every look is a template

We run [Concerto](https://github.com/concerto/concerto), the open-source digital-signage system, on a Raspberry Pi 4.
The TVs around the house show Raspberry Pi players in kiosk mode. Each room's screen changes with the season
(winter, spring, summer, autumn, Christmas...) and with the time of day, without anyone touching it.

## Two rules that kept it maintainable

1. **Never bake words into pictures.** Backgrounds are decoration only - no text, no logos, no clocks. Every word,
   logo, clock and message is a Concerto field or a sticker placed *over* the background, with fonts and colours in
   the template's field styles. Then anyone can change a screen from Concerto's web page instead of re-running a
   script to redraw an image.
2. **Every new look gets its own template.** A season, a room style or a special mode is a named Concerto
   *template* (background + field positions + styles), not just swapped content on one template. Templates show up in
   Concerto's list, so a look made for one room can be picked for another.

## How the seasons switch themselves

Concerto's **template schedules** pick a template per screen by date range, weekday and time, with a priority.
Our pattern:

| Schedule | Dates | Days / times | Priority |
|---|---|---|---|
| Everyday look | all year | all day | 1 (lowest) |
| Season (e.g. winter) | 01/12 - 28/02 | all day | 5 |
| Christmas | 01/12 - 06/01 | all day | 6 |
| Friday evening | 01/11 - 06/01 | Fri 18:30 - 24:00 | 7 |

The highest priority that matches now wins, so a short special period simply sits on top of the season.

## Tips

- **Preview with the real date.** To check a season, ask Concerto which template it would pick on a real date in that
  season (Rails runner: the screen's `template_for` at that time), rather than forcing a template by hand - forcing
  hides schedule mistakes.
- **Kiosk players:** Chromium in kiosk mode on a Pi, pointed at the screen's player URL. Restart the browser (not the
  Pi) after a schedule change if you need it to switch at once.
- **No videos on the screens.** Slow Pis stutter; stills, text and gentle CSS animation look better.
- **Script your templates.** We create each template with a small `rails runner` script (background, positions,
  styles) kept in version control, so a lost database can be rebuilt.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
