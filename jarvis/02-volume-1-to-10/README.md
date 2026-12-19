<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# 02 - Volume 1 to 10 by voice

## The problem
Built-in volume commands move in percentages, and people think in "volume 6". Worse, Jarvis replied *before* changing
the volume, so you heard the confirmation at the old level and couldn't judge the new one.

## What we did
- One `input_number` per satellite holding a **level 1-10**, mapped to the speaker's real volume by a curve.
- "**volume up / down**" moves the level by 1 (clamped 1..10); "**set the volume to N**" sets it (N above 10 is read as
  a percentage, so "set the volume to 60" becomes 6).
- The script **sets the speaker first and waits**, then returns the reply - so "Volume 7, sir." plays *at* 7.
- Lots of wordings, because speech recognition hears "set your volume to 6", "set volume 10", "turn it up"...

## Sketch
```yaml
# custom_sentences/en/volume.yaml
language: en
intents:
  JarvisVolume:
    data:
      - sentences:
          - "[turn [the]] volume (up|down)"
          - "turn it (up|down)"
          - "set [the|your] volume [to|at] {level}"
          - "volume {level}"
lists:
  level:
    range: { from: 1, to: 100 }
```
```yaml
# script: the important part is the ORDER - apply, wait, then answer
sequence:
  - variables:
      cur: "{{ states(level_entity) | int(5) }}"
      new: >-
        {% if op == 'up' %}{{ [cur + 1, 10] | min }}{% elif op == 'down' %}{{ [cur - 1, 1] | max }}
        {% else %}{% set n = level | int %}{{ n if n <= 10 else (n / 10) | round | int }}{% endif %}
  - action: input_number.set_value
    target: { entity_id: "{{ level_entity }}" }
    data: { value: "{{ new }}" }
  - action: script.satellite_volume_apply      # your script that turns 1-10 into the player's volume_level
  - variables:
      out: { speech: "{{ 'Volume is already at ' ~ new if new == cur else 'Volume ' ~ new }}, sir." }
  - stop: done
    response_variable: out
```

## A rule worth copying
**Never raise a volume as a side effect or a test.** We once restored a speaker "to where it was" and woke someone up.
Lowering is fine; anything louder is asked for first.

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
