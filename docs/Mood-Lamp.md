# Mood Lamp – Scenes, Parties and Holidays

Plays moods on color lamps: a sleepy night light, a cozy evening, a party, the holidays and more. Made for the Aqara
Floor Lamp T1, and works with any color light. Create one automation per room or group of lamps.

## Setting it up

The lamps turn on and off the same way as [Adaptive Lights](Adaptive-Lights.md), and each time slot can play its
own mood.

1. **Lamp and mood:** pick the lamps, choose how they turn on and off (**Motion or presence sensors**, or **A
   schedule only**), and the **Room's mood**.
2. **Presence** (sensors only): pick the sensors and how long the room must be empty before the lamps go off.
3. **When the lamps should be on:** set the first time slot. Use **Add another time slot** to show the next one,
   up to four. Each slot has:
   - **From** and **Until**. Until can be after midnight. The same time for both means all day.
   - **Lamps on:** for the whole time slot, only while it's dark, or only if it's dark at the start.
   - **Days** the slot starts on.
   - **Brightness:** 0 keeps the mood's own brightness.
   - **Mood:** the mood this slot plays, or **Room's mood**.
   - **Start and end up to this much later:** a random delay, different each day.
   - **End early when any of these turn on:** for example a bed sensor.
4. **What counts as dark:** the sun is down, the light sensor says dark, or both.

Lamps are on while any time slot says on, and go off once none does. The first slot that's on with its own mood
picks the mood; otherwise the room's mood plays.

That's a working setup. The defaults turn the lamps on with Cozy whenever the sun is down.

**Moods you switch by hand.** Add a mood picker:

1. Go to **Settings → Devices & services → Helpers → Create helper → Dropdown**. Name it, for example, "Living room
   mood", and add the moods you want as options, spelled as in the table below (case, emoji and punctuation don't
   matter, so "🎉 Party" works). Add **Off** too.
2. Pick it as the **Mood picker**. Its mood then replaces the **Room's mood**, and choosing one plays it right away.
   **Off** turns the lamps off; the next time the schedule turns them on, the **Room's mood** plays.

## Common setups

- **Living room in the evening:** a schedule, one all-day slot, only while it's dark, Room's mood Cozy.
- **Party on weekend evenings:** slot 1 all day, only while it's dark, with the Room's mood (Cozy). Slot 2 from
  20:00 until 23:30 on Friday and Saturday, only while it's dark, with Party. Slots with the Room's mood don't pick
  the mood, so Party plays inside slot 2 and Cozy the rest of the evening.
- **Christmas season:** a slot only while it's dark with the Christmas mood, or turn on **Celebrate holidays** so
  Cozy turns into Christmas from December 1 to 26.
- **Hallway mood light:** presence sensors, one all-day slot, only while it's dark, Sleepy nightlight.
- **Bedroom:** turn on **Use a bed sensor**: a mood while you're in bed, off once the night starts, and a night light
  when you get up at night.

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

Zones need a Zigbee2MQTT release that knows the lamp's zones. Support for them (`segment_colors` and `scene` on the
LB-L18D) was added to Zigbee2MQTT's device library on 2026-12-06, after zigbee-herdsman-converters 26.140.0, so it
arrives with the next Zigbee2MQTT release. You can tell your version has it when the lamp's **Exposes** tab in
Zigbee2MQTT lists zone or scene settings, not only light, effect and power-on behavior.

Each time a mood starts, the blueprint checks that Zigbee2MQTT took the zone colors. If it didn't within 5 seconds, the
mood plays as whole-lamp colors instead, and one warning goes to the Home Assistant log. Until you update Zigbee2MQTT,
you can turn off **Paint the lamp's zones** to skip that check (and the one error it leaves in the Zigbee2MQTT log).
Moving zone moods repaint the lamp at most every 2 seconds.

## Bed sensor

Turn on **Use a bed sensor** in the first section. Then:

- **In bed** before the night starts: lamps that are on play **Mood in bed** (Sleepy nightlight by default; Off turns
  them off). **Turn off after being in bed for** turns them off after a while (0 = leave it to you).
- **At night** (between **Night starts** and **Night ends**): getting into bed turns the lamps off, and getting up
  plays the **Night light** mood.

The bed sensor must be occupied for 3 seconds, and empty for **Out of bed for**, to count, and a sensor coming back
after a restart doesn't count, as in Adaptive Lights.

## Manual changes

**Pause after someone changes a lamp by hand** is on by default, for 60 minutes: a lamp turned on with its button,
the app, voice or another automation stays on (with the mood brought back), and one turned off stays off. Changes in
the first 5 minutes after a restart don't count.

## Holidays

With **Celebrate holidays** on, the moods you choose (Cozy by default) play the holiday's colors on these days. The
**Holiday** mood always plays today's holiday:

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

- If the zones don't change on a Zigbee2MQTT version that supports them, check the automation's trace and the
  Zigbee2MQTT log.
- Moving moods send a command every second or so (Candlelight a few times a second) for as long as they play. That
  is fine for a lamp or two; for many lamps in one automation, choose a slower speed.
- After a restart, a lamp that was on picks up its mood again.
- The schedule is re-checked every 5 minutes (under **Advanced**), which also places the random start times.
- Turning a lamp off stops the mood. Changing its color by hand while a moving mood plays only lasts until the next
  step; pick a still mood, or Off, first.
- Under **Advanced**, **Debug logging** writes one line per run to the Home Assistant log.
