# Mood Lamp – Scenes, Parties and Holidays

Plays moods on color lamps: a sleepy night light, a cozy evening, a party, the holidays and more. Made for the Aqara
Floor Lamp T1, and works with any color light. Create one automation per room or group of lamps.

## Setting it up

**One mood for the room.** Create the automation, pick the lamps and choose a **Mood**. Whenever a lamp is turned on,
by its own button, the app or Home Assistant, it plays that mood. No helper is needed.

**Moods you switch between.** Add a mood picker:

1. Go to **Settings → Devices & services → Helpers → Create helper → Dropdown**. Name it, for example, "Living room
   mood", and add the moods you want as options, spelled as in the table below (case, emoji and punctuation don't
   matter, so "🎉 Party" works). Add **Off** too.
2. Pick it as the **Mood picker** in the automation. **Mood** is then not used.
3. Choose a mood in the dropdown, from a dashboard, by voice ("set Living room mood to Party") or from another
   automation. The lamps play it until you pick another one or turn them off. Turning a lamp on brings the current
   mood back, and **Off** turns the lamps off.

## Moods

| Option | What it looks like |
|---|---|
| Cozy (or Relax) | Warm white, 2200 K. With zones, a soft amber gradient |
| Reading | Neutral white, 4000 K, bright |
| Focus | Cool daylight, 5500 K, full brightness |
| Sleepy nightlight | Very dim amber. With zones, only the bottom quarter glows |
| Movie night | Dim indigo and violet. With zones, only the lower part glows |
| Candlelight | Warm, flickering like a flame |
| Sunset | Orange, pink and purple, slowly flowing |
| Sunrise | Fades from deep red to warm white over **Sunrise takes** (20 minutes), then stays on |
| Ocean | Blues and teals, slowly flowing |
| Aurora | Greens and purples, flowing |
| Romance | Deep reds and pinks, breathing |
| Rainbow | The whole rainbow, flowing |
| Party | Fast random colors (with zones, in blocks up the lamp) |
| Holiday | Today's holiday from the Holidays table below, or Cozy on other days. All of December up to the 26th is Christmas |
| Christmas | Red, green and warm white, moving stripes |
| New Year | Gold, silver and white, twinkling |
| Valentine's Day | Reds and pinks, breathing |
| St. Patrick's Day | Greens and gold, flowing |
| Fourth of July | Red, white and blue, moving stripes |
| Halloween | Orange, purple and slime green, twinkling |
| Thanksgiving | Autumn ambers and reds, still |
| Hanukkah | Blue and white, flowing |
| My mood | Your own colors (turn on **Add my own mood**; you can rename it) |
| Aqara scene 12 | The lamp's own built-in scene 0 to 47 (zones only) |
| Off | Turns the lamps off |

Other names work too: Nightlight, Sleep, Movie, TV, Candle, Fireplace, Wake up, Northern lights, Date night, Disco,
Xmas, NYE, 4th of July, Spooky, Autumn and Chanukah.

Moving moods change every second or so. Use **Speed of moving moods** under **Tuning** to slow them down or speed
them up, and **Brightness** to make every mood dimmer or brighter in that room.

## Zones (Zigbee2MQTT)

The Floor Lamp T1 has 18 zones, zone 1 at the bottom. How much of that Home Assistant can use depends on how the lamp
is paired:

- **Matter over Thread:** Home Assistant sees one color light (plus a Music sync switch). Every mood works, as one
  color at a time for the whole lamp.
- **Zigbee2MQTT:** turn on **Paint the lamp's zones** and pick the same lamps as devices. Moods then show as
  gradients, stripes and moving patterns along the lamp, and the lamp's own scenes can be started by number.

The blueprint sends the zone colors to Zigbee2MQTT on `<base topic>/<device name>/set`, so the device name in Home
Assistant must still match the friendly name in Zigbee2MQTT (it does unless you renamed one of them by hand). White
moods (Reading, Focus) always use the lamp's white light, which is better than mixing white from colors.

## Turn on when it gets dark

Picks a light sensor and a mood. When it has been dark for a few minutes and the lamps are off, they turn on with that
mood (with a mood picker, the picker is set to it). With **Turn off when it gets light again**, the lamps turn off
once it's light outside, if they are still on with that mood (without a picker, if they are on at all). An outdoor light sensor works best.

## Mood changes

Up to two rules, for example: when the TV plays, switch to Movie night, and when it has stopped for 30 seconds, go
back to Cozy. Anything that turns on, plays, comes home or opens counts. By default a rule only changes lamps that are
already on; turn off **Only while the lamps are on** to let it switch them on too. For **When they turn off again**
to work with a mood picker, the rule's mood must be one of the picker's options.

## Holidays

With **Celebrate holidays** on, the moods you choose (Cozy by default) play the holiday's colors on these days, and
the **Holiday** option always does:

| Holiday | Days |
|---|---|
| New Year | December 31 and January 1 |
| Valentine's Day | February 14 |
| St. Patrick's Day | March 17 |
| Fourth of July | July 4 |
| Halloween | October 24 to 31 |
| Thanksgiving | The fourth Thursday of November |
| Christmas | December 1 (or the day you set) to December 26 |

Hanukkah moves every year, so pick it by hand.

## Notes

- **Not yet tried on a real Floor Lamp T1.** The zone commands follow the Zigbee2MQTT documentation for the lamp
  (`segment_colors` and `scene`). If the zones don't change, check the automation's trace and the Zigbee2MQTT log.
- Moving moods send a command every second or so (Candlelight a few times a second) for as long as they play. That
  is fine for a lamp or two; for many lamps in one automation, choose a slower speed.
- After a restart, a lamp that was on picks up its mood again.
- Turning a lamp off stops the mood. Changing its color by hand while a moving mood plays only lasts until the next
  step; pick a still mood, or Off, first.
- Under **Advanced**, **Debug logging** writes one line per run to the Home Assistant log.
