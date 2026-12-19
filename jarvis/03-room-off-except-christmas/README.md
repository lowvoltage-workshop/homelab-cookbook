<img src="../../assets/btb-logo.png" alt="BlueTECHBureau" width="56" align="right">

# 03 - "Bedroom off": everything in the room, except the Christmas lights

## The problem
Our room commands turned off one light group, so "bedroom off" left lamps, the TV and the speaker on. And when we made
it thorough, Jarvis took **6 seconds** to answer - he waited for every TV to confirm it was off.

## What we did
[room_off_script.yaml](room_off_script.yaml) - one script for every room, driven by Home Assistant **areas**:

- every `light.*` in the area (plus the room's light group), the room's plug switches, its TVs, its heater, and
  *stops* music on its speakers;
- **skips** anything matching a keep-list: Christmas plugs, plugs that power computers or screens, camera settings,
  assistant switches (mute, wake sound...), child locks;
- the voice command **starts the script in the background and answers at once** ("The bedroom is off, sir.").

```yaml
# intent_script - answer now, switch in the background
BedroomOff:
  action:
    - action: script.turn_on
      target: { entity_id: script.jarvis_room_off }
      data: { variables: { room: bedroom } }
  speech:
    text: "The bedroom is off, sir."
```

## Tips
- **Check the list before you trust it.** Render the template in Developer Tools first - we found "lights" named
  *Cooker*, *Toaster* and *Fridge* (lamps on smart plugs, as it happens, but ask before switching anything that might
  be an appliance).
- Add wordings people really use: "turn off everything in the bedroom", "switch the bedroom off", "bedroom off please".
- Add the phrases to the speech-to-text prompt too ([recipe 01](../01-mlx-speech-to-text/)) - "bedroom off" was heard
  as "bad dream off".

---
© 2026 BlueTECHBureau · Pól Hayes. MIT licence.
