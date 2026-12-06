# Mood Lamp – Scenes, Parties and Holidays

Plays moods on color lamps: a sleepy night light, a cozy evening, a party, the holidays and more. Made for the Aqara
Floor Lamp T1, and works with any color light. Create one automation per room or group of lamps.

## Setting it up

**One mood for the room.** Create the automation, pick the lamps and choose the **Room's mood**. Whenever a lamp is
turned on, by its own button, the app or Home Assistant, it plays that mood. No helper is needed.

**Moods that change by themselves.** Turn on **Change the mood at moments** and set up to six moments, for example
Cozy when it gets dark, Movie night while the TV plays and off when it gets light. See [Moments](#moments).

**Moods you switch between.** Add a mood picker:

1. Go to **Settings → Devices & services → Helpers → Create helper → Dropdown**. Name it, for example, "Living room
   mood", and add the moods you want as options, spelled as in the table below (case, emoji and punctuation don't
   matter, so "🎉 Party" works). Add **Off** too.
2. Pick it as the **Mood picker** in the automation. **Room's mood** is then not used.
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
| My mood, My mood 2, My mood 3 | Your own moods (turn on **Add my own moods**; you can rename them) |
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

## Moments

A moment changes the mood when something happens. Turn on **Change the mood at moments** to show Moment 1, and use
**Add another moment** at its end to show the next, up to six. Each moment has:

- **Starts when:** it gets dark or light (by the **Light sensor** at the top; an outdoor sensor works best), at a
  time, at sunset or sunrise (earlier or later by up to a few hours), when something turns on (presence sensors, a TV
  that plays, a bed sensor, a door, a switch, a person coming home), or when a lamp is turned on.
- **Mood** and **Brightness** (0 keeps the mood's own brightness).
- **Only if** settings, all optional: whether the lamps must be on or off, a time window (the same time twice means
  all day, and it can run past midnight), days of the week, a date range that repeats every year (or holidays only),
  and people or sensors that must be home or on.
- **Ends when:** never (until something else changes the mood), when the things that started it turn off (for
  presence sensors, after the room has been empty for a while), when it gets light, at a time, or after a while.
  **Then** it goes back to the room's mood, turns the lamps off, or switches to another mood.

"Go back to the room's mood" returns to a moment that still applies (for example, still dark), or else to the mood
picker's mood or the **Room's mood**.

When a lamp is turned on by hand, a "lamp is turned on" moment that fits comes first. Otherwise the last moment whose
start still holds (still dark, TV still playing, inside its time) plays, and otherwise the room's mood. The same
happens after a restart if a lamp is on.

**Example for a living room:**

| Moment | Starts when | Mood | Only if | Ends when, then |
|---|---|---|---|---|
| 1 | It gets dark | Cozy | Lamps off | Never |
| 2 | TV playing | Movie night, 20% | | TV off for 1 minute, back |
| 3 | Bed sensor on | Sleepy nightlight | From 21:00 until 06:00 | Never |
| 4 | It gets light | Off | | Never |
| 5 | It gets dark | Christmas | Dec 1 to Dec 26 | Never |

Moment 5 comes after moment 1, so in December it wins when both start at once. Moments that start from the same thing
at the same time play in order, and the last one wins.

## Holidays

With **Celebrate holidays** on, the moods you choose (Cozy by default) play the holiday's colors on these days. The
**Holiday** mood always plays today's holiday, and a moment's **Only on these dates: Holidays** uses the same days:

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
- After a restart, a lamp that was on picks up its mood again. A moment's end that was waiting starts counting again.
- Turning a lamp off stops the mood. Changing its color by hand while a moving mood plays only lasts until the next
  step; pick a still mood, or Off, first.
- Under **Advanced**, **Debug logging** writes one line per run to the Home Assistant log.
