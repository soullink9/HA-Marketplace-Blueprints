# Mood Lamp – Scenes, Parties and Holidays

Plays moods on color lamps: a sleepy night light, a cozy evening, a party, the holidays and more. Made for the Aqara
Floor Lamp T1, and works with any color light. Create one automation per room or group of lamps.

## Setting it up

The lamps turn on and off the same way as [Adaptive Lights](Adaptive-Lights.md), and each time slot can play its
own mood.

1. **Lamp and mood:** pick the lamps, choose how they turn on and off (**Motion or presence sensors**, or **A
   schedule only**), and the **Room's mood**: first its type (Everyday and relaxing, Nature, Party and fun, Seasons,
   Holidays, My own moods), then the mood from that type's list.
2. **Presence** (sensors only): pick the sensors and how long the room must be empty before the lamps go off.
3. **When the lamps should be on:** set the first time slot. Use **Add another time slot** to show the next one,
   up to four. Each slot has:
   - **From** and **Until**. Until can be after midnight. The same time for both means all day.
   - **Lamps on:** for the whole time slot, only while it's dark, or only if it's dark at the start.
   - **Days** the slot starts on.
   - **Brightness:** 0 keeps the mood's own brightness.
   - **Mood:** **Room's mood**, or a type and then the mood this slot plays.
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

## Trying a mood

1. Set the **Room's mood** to the mood you want to see and save. Saving plays the new mood right away if the lamps
   are on.
2. To play it now whatever the schedule, open the automation, use the **⋮** menu and choose **Run**. The lamps turn
   on and play the mood.
3. Look in **Settings → System → Logs** for two lines that start with `[Mood Lamp]`. The first one says which mood
   played, at what brightness, and whether the zones were used (and if not, why). With zones, the second one shows
   exactly what was sent to Zigbee2MQTT. In Zigbee2MQTT, the lamp's state then shows the same `custom_effect` or
   `custom_scene`.

If the log says the mood was sent but the lamp doesn't change, check the Zigbee2MQTT log for an error at the same
time. If no `[Mood Lamp]` line appears, open the automation's **Traces** to see where the run stopped.

A clean setup that only needs the lamp and a mood, on from 8 AM to 11 PM:

```yaml
alias: Living room lamp
use_blueprint:
  path: soullink9/mood_lamp.yaml
  input:
    lamps:
      - light.aqara_floor_lamp_t1
    control_mode: schedule
    fixed_mood: christmas
    on_time: "08:00:00"
    off_time: "23:00:00"
    slot_1_when: always
```

Everything else keeps its default, including zones, which are found by themselves. Settings from older versions of
this blueprint (rules, moments, `use_dark`, `light_sensor`) do nothing anymore, and you can delete them.

## Common setups

- **Living room in the evening:** a schedule, one all-day slot, only while it's dark, Room's mood Cozy.
- **Party on weekend evenings:** slot 1 all day, only while it's dark, with the Room's mood (Cozy). Slot 2 from
  20:00 until 23:30 on Friday and Saturday, only while it's dark, with Party. Slots with the Room's mood don't pick
  the mood, so Party plays inside slot 2 and Cozy the rest of the evening.
- **Christmas season:** a slot only while it's dark with the Christmas mood, or turn on **Celebrate holidays** so
  Cozy turns into Christmas from December 1 to 26.
- **A different mood through the day:** slot 1 from 07:00 to 17:00 with Energize, slot 2 from 17:00 to 21:00 with
  Golden hour, slot 3 from 21:00 to 23:00 with Bedtime. Up to four slots, each with its own mood.
- **Music on Friday nights:** a slot from 20:00 to 23:00 on Fridays with Party and fun → Music sync.
- **Hallway mood light:** presence sensors, one all-day slot, only while it's dark, Sleepy nightlight.
- **Bedroom:** turn on **Use a bed sensor**: a mood while you're in bed, off once the night starts, and a night light
  when you get up at night.

## Moods

Pick a type first, then the mood. With zones, moving moods run as the lamp's own smooth effect; on the whole lamp,
each color blends slowly into the next.

**Everyday and relaxing**

| Mood | What it looks like |
|---|---|
| Cozy | Warm white, 2200 K. With zones, a soft amber gradient |
| Warm white | Soft white, 2700 K |
| Dinner | Warm white, 2400 K, dimmed |
| Golden hour | Warm gold and amber, still |
| Reading | Neutral white, 4000 K, bright |
| Focus | Cool daylight, 5500 K, full brightness |
| Energize | Crisp daylight, 6500 K, full brightness |
| Candlelight | Warm amber, gently flickering like a flame |
| Romance | Deep reds and pinks, slowly breathing |
| Movie night | Dim indigo and violet. With zones, only the lower part glows |
| Zen | Soft sage, sea blue and mist, drifting very slowly |
| Meditation | Deep violet and blue, slowly breathing |
| Bedtime | Dim ember. With zones, only the lower half glows |
| Sleepy nightlight | Very dim amber. With zones, only the bottom quarter glows |

**Nature**

| Mood | What it looks like |
|---|---|
| Sunrise | Fades from deep red to warm white over **Sunrise takes** (20 minutes), then stays on |
| Sunset | Orange, pink and purple, drifting very slowly |
| Ocean | Blues and teals. With zones, a slow wave |
| Lagoon | Turquoise and aqua. With zones, a slow wave |
| Tropical | Turquoise, coral and sunshine |
| Forest | Leafy greens |
| Cherry blossom | Soft pinks |
| Lavender field | Lilac and lavender |
| Desert dusk | Sand, terracotta and amber, still |
| Aurora | Greens and purples. With zones, a slow wave |
| Galaxy | Deep purple, magenta and blue |
| Starry night | Dark blue with twinkling stars |
| Moonlight | Dim silvery blue, still |

**Party and fun**

| Mood | What it looks like |
|---|---|
| Party | Lively colors, blended rather than flashing. With zones, comets racing up the lamp |
| Music sync | The lamp follows the music with its own microphone. Needs a lamp with a Music sync switch (Zigbee2MQTT with zones, or Matter); other lamps play Party |
| Rainbow | The whole rainbow, flowing |
| Neon | Hot pink, cyan and violet |
| Synthwave | Pink, purple, cyan and orange |
| Gaming | Green, blue and purple |
| Lava lamp | Red, magenta and orange, drifting slowly |
| Birthday | Pink, gold, sky blue and lilac, twinkling |
| Fireworks | Red, white, blue and gold bursts |

**Seasons**

| Mood | What it looks like |
|---|---|
| Spring | Fresh green, blossom pink and soft yellow |
| Summer | Sunshine, sky blue and coral |
| Autumn | Ambers, rusts and reds |
| Winter | Icy blue and white |
| Snowfall | White and pale blue, twinkling |

**Holidays:** Today's holiday (the holiday from the table under Holidays, or Cozy on other days), and each holiday by
name. **My own moods:** your own colors (turn on **Add my own moods**; you can rename them).

**Other options:** with a mood picker, "Aqara scene 12" starts the lamp's own built-in scene 0 to 47 (zones only), and
"Off" turns the lamps off. Other names work in a mood picker too, for example Relax, Nightlight, Sleep, Movie, TV,
Candle, Fireplace, Wake up, Northern lights, Date night, Spa, Yoga, Beach, Space, Retro, Disco, Dance, Xmas, NYE,
4th of July, Spooky and Fall.

Moving moods never jump: on the whole lamp each color blends into the next over several seconds (12 seconds for
Halloween, 20 for Sunset). Use **Speed of moving moods** under
**Tuning** to slow them down or speed them up, and **Brightness** to make every mood dimmer or brighter in that room.

## Zones (Zigbee2MQTT)

The Floor Lamp T1 has 18 zones, zone 1 at the bottom, and plays effects by itself. How much of that Home Assistant can
use depends on how the lamp is paired:

- **Matter over Thread:** Home Assistant sees one color light (plus a Music sync switch). Every mood works, as one
  color for the whole lamp that blends slowly into the next.
- **Zigbee2MQTT with zone support:** moods show as gradients along the lamp (Cozy, Thanksgiving), light only the
  lower zones (Sleepy nightlight, Movie night), or start one of the lamp's own effects with the mood's colors (a wave
  for Ocean, a slow chase for Christmas, comets for Party). The lamp animates by itself, so it stays smooth and
  Home Assistant sends one command per mood instead of a stream of them.

**Use the lamp's zones** is on by default and finds the lamps by itself: a lamp is used with zones when its
Zigbee2MQTT device in Home Assistant has a **Custom effect** entity. Otherwise it plays whole-lamp colors and no zone
commands are sent. White moods (Reading, Focus) always use the lamp's white light.

### Zone support in Zigbee2MQTT

Zigbee2MQTT releases up to now (zigbee-herdsman-converters 26.140.0) know the lamp only as a plain color light: its
**Exposes** tab lists light, effect and power-on behavior. Zones, effects and scenes were added upstream on
2026-12-06 and arrive with the next Zigbee2MQTT release. Until then, add them with the converter file from this repo:

1. Download [`zigbee2mqtt/aqara_floor_lamp_t1.js`](../zigbee2mqtt/aqara_floor_lamp_t1.js).
2. Put it in a folder named `external_converters` next to Zigbee2MQTT's `configuration.yaml` (with the Home Assistant
   add-on that is usually `/config/zigbee2mqtt/`). Create the folder if it isn't there.
3. On Zigbee2MQTT 2.11 or newer, make sure external converters are allowed. Open `configuration.yaml` and search
   for `enable_external_js`:
   - **Found as `enable_external_js: false`** (new installs write this under `advanced:`): change `false` to `true`.
     Don't add a second line, because a setting listed twice makes the whole file invalid.
   - **Not in the file:** nothing to do. Zigbee2MQTT allows external converters unless the file turns them off.

   Zigbee2MQTT refuses to start with "configuration.yaml is invalid" when the file isn't valid YAML, for example when
   a setting or `advanced:` appears twice, or when a line is indented with a tab or a different number of spaces
   than the lines around it.
4. Restart Zigbee2MQTT. Its log should mention the external converter `aqara_floor_lamp_t1.js` at startup, with no
   error.
5. Check the lamp in Zigbee2MQTT: its description reads "Floor lamp T1 (zones, effects and scenes)", and its
   **Exposes** tab lists Scene, Custom scene, Custom effect, Segment colors and Music sync. In Home Assistant, the
   lamp's device page gains a **Custom effect** entity.
6. Pick a mood (or turn the lamp off and on). From then on the lamp plays its moods with zones.

Until all of this is in place, the moods play as whole-lamp colors, and each mood start writes a warning to the
Home Assistant log that names the lamp and says zones aren't available yet.

It needs Zigbee2MQTT 2.0 or newer. After a Zigbee2MQTT release brings the same support, delete the file and restart
Zigbee2MQTT. The device keeps the same entities, so nothing else changes.

The blueprint sends to `<base topic>/<device name>/set`, so the device name in Home Assistant must still match the
friendly name in Zigbee2MQTT (it does unless you renamed one of them by hand). If **Lamps** is a light group, pick the
lamps' devices under **More lamps in Zigbee2MQTT**.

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
| Epiphany | January 6 |
| Martin Luther King Jr. Day | The third Monday of January |
| Valentine's Day | February 14 |
| Presidents' Day | The third Monday of February |
| St. Patrick's Day | March 17 |
| Good Friday | Two days before Easter |
| Easter | Easter Sunday (worked out for each year) |
| Mother's Day | The second Sunday of May |
| Memorial Day | The last Monday of May |
| Pentecost | Seven weeks after Easter |
| Father's Day | The third Sunday of June |
| Juneteenth | June 19 |
| Fourth of July | July 4 |
| Labor Day | The first Monday of September |
| Halloween | October 24 to 31 |
| Veterans Day | November 11 |
| Thanksgiving | The fourth Thursday of November |
| Christmas | December 1 (or the day you set) to December 26 |

## Notes

- If the zones don't change, check that the lamp has a **Custom effect** entity, then the automation's trace and the
  Zigbee2MQTT log. The effect names come from what the effects look like (Aqara publishes none), so tell us if one
  looks different from its description.
- On the whole lamp, moving moods send a command every few seconds (Candlelight about once a second) for as long as
  they play. With zones, each mood is one command.
- After a restart, a lamp that was on picks up its mood again.
- The schedule is re-checked every 5 minutes (under **Advanced**), which also places the random start times.
- Turning a lamp off stops the mood. Changing its color by hand while a moving mood plays only lasts until the next
  step; pick a still mood, or Off, first.
- Under **Advanced**, **Debug logging** writes one line per run to the Home Assistant log.
