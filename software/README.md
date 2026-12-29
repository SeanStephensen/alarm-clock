# Vak app

The iPhone app that sets the clocks. An alarm is a **cairn**, and each sentence in it is a **stone**. This is the first working version: everything runs on the phone, with practice clocks, because no Vak clock exists yet.

## What it does now
- Opens on the next cairns. Tap one to see its stones, tap a stone to change it, turn the stone to change its time.
- Seven kinds of stone, each with its own colour and its own sign, so nobody has to tell them apart by colour alone:

| Stone | What it does | Colour |
|---|---|---|
| Sunrise | The light climbs | Clay |
| Chime | A soft sound wakes you | White oak |
| Thunder | A loud sound gets you up | Ink |
| Note | Your words on the clock's screen | Pine |
| Rain | A sound to sleep to | Frost |
| Sunset | The light goes down | Dusk |
| Tide (optional) | Wakes you again if you go back to bed | Gorse |

- The waking stone (the first chime) carries the other morning stones when it turns, so the sunrise stays ahead of it and the kitchen stays behind it.
- A stone can rest once. It loses its colour, only that date is affected, and every other stone stays armed (R-02).
- Each stone that rings says how it stops: change its position (the default), touch the top, or rock it. Changing position works from either rest, so it doesn't matter how the clock stood at bedtime. The rule and its odd cases are in `app/src/moves.ts` and `docs/firmware-outline.md`.
- The tide stone needs a bed sensor (R-79) and is only offered once one is on. Its time is a cutoff. It starts watching five minutes after the last morning chime or thunder, and wakes you if the bed holds weight for the minutes you set. With no sensor, or one that is offline, it does nothing and every other stone is untouched. It can never stop an alarm.
- The room plays the next cairn through, minute by minute. When a clock rings, time slows down and you can stop it there.
- Day and evening views, changed by the clocks' wake-up and bedtime, by the sun, or by hand.
- Clocks belong to a group (R-78). A clock carries no owner, so a shared clock can sit in two groups later without a new data shape.

## What is pretend
Saving, the update screen, the bed sensor and "Add a clock" show how they will look and feel. They reach no clock or sensor. The app plays no sound yet.

## Layout
- `app/src/model.ts`, `logic.ts`, `moves.ts`, `sun.ts`: the alarm rules, with no screen code, so they can be tested alone and moved elsewhere
- `app/src/screens/`: one file per screen or small group of screens
- `app/src/art.ts`: the list of pictures
- `app/assets/`: rendered stones and rooms from the clock model
- `app/test/`: tests for the rules

## Run it
The Sen fonts are not in this public repo. Copy `SenLine-Regular.ttf`, `SenLine-Light.ttf` and `SenBrush-Regular.ttf` from the font repo into `app/assets/fonts/` first.

```
cd software/app
npm install
npm test        # alarm rules
npm run check   # types
npm start       # opens in Expo Go on the phone, or press w for a browser
```

Built with Expo SDK 58 and React Native. Libraries used, all MIT: expo and its font, haptics, location, asset and status bar packages, react, react-native, react-native-svg, react-native-web, async-storage. The clock model in the room pictures is this repo's own CAD.
