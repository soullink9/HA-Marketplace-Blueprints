# Changelog

Releases use date versions (`YYYY.M.D`) from 2026.11.29 on; earlier releases kept their `0.x.y` numbers. A
blueprint's own version only changes in releases that change that blueprint, so it shows the release it last changed
in.

## 2026.12.23

### Bathroom Fan (v2026.12.23)

- **A dip in humidity no longer cuts the fan out mid-shower.** When humidity fell below the turn-on level for 5
  minutes during a shower, the fan (or light/fan combo) turned off, then on again at the next jump. With **Detect
  showers** and **Turn off once humidity stops falling** on, the fan now keeps running until the room is back close to
  the rest of the house or humidity stops changing, for at most about 30 minutes below the limit. After a shower it
  can run a little longer than before.

## 2026.12.22.2

### Adaptive Lights (v2026.12.22.2)

- **A nap before dark no longer keeps the lights off all evening.** With a bed sensor under **End early when any of
  these turn on**, being in bed at any point after the slot's start ended the slot, even if the lights had not come on
  yet. In a slot set to **Only while it's dark**, the slot now ends early only once the lights have been on. If you're
  in bed when it gets dark, the lights wait until you get up.

## 2026.12.22

### Bathroom Fan (v2026.12.22)

- **A Home Assistant restart no longer cuts the fan out mid-shower.** After a restart, the automation turned a running
  fan (or light/fan combo) off as soon as the humidity sensor came back, if humidity was still under the turn-on
  level. The fan then stayed off until humidity had climbed enough to count as a new shower. Now a fan that is on
  after a restart keeps running until the room has dried out.
- **"Turn off once humidity stops falling" survives a restart.** With **Turn the fan on when humidity is high** on,
  the automation picks up watching a running fan again. Before, a restart cancelled it.

## 2026.12.14.4

No changes to the blueprints. Each one now has its own icon.

- **Blueprint icons.** Every blueprint folder has an `icon.png` (256×256) and an `icon@2x.png` (512×512) in the
  style of the project icon: a bulb with the sun and moon for Adaptive Lights, a glowing floor lamp for Mood Lamp,
  open curtains for Curtains, air flowing through a house for Indoor Air, a fan and a water drop for Bathroom Fan,
  a wireless button for Zigbee2MQTT Button and a sprinkler for Lawn Watering.

### Repository

- The icons' SVG sources are in `docs/images/blueprints/`, and a test checks that every blueprint has both sizes and
  an icon of its own.

## 2026.12.14.2

Both blueprints that send notifications work with Matrix rooms from the Matrix Server integration: pick the room's
notify entity where you pick other notification targets.

### Indoor Air (v2026.12.14.2)

- **Matrix rooms** are named in the **Notify** setting and on the docs page.
- **A failed notification no longer stops the boost.** If the message about bad air couldn't be sent (for example
  because the phone or the Matrix server was unreachable), the run stopped there and the fan stayed on the boost
  speed. Now the fan still goes back once the air is clean.

### Lawn Watering (v2026.12.14.2)

- **Matrix rooms** are named in **Other notification targets** and on the docs page.
- **A failed phone notification no longer stops the rest.** If sending to the phones failed, the other targets
  (such as a Matrix room) never got the message, and a failed "started" message even cancelled that day's watering.
  Now every target still gets it and watering goes on.

## 2026.12.6.9

### Mood Lamp (v2026.12.6.9)

- **Pick a type, then the mood.** Every mood setting (the room's mood, each time slot, in bed and the night light)
  first asks for the type (Everyday and relaxing, Nature, Party and fun, Seasons, Holidays, My own moods) and then
  shows only that type's moods. Existing automations keep their moods.
- **60 moods.** New everyday moods (Warm white, Dinner, Golden hour, Energize, Zen, Meditation, Bedtime), nature
  moods (Lagoon, Tropical, Forest, Cherry blossom, Lavender field, Desert dusk, Galaxy, Starry night, Moonlight),
  party moods (Neon, Synthwave, Gaming, Lava lamp, Birthday, Fireworks) and seasons (Spring, Summer, Autumn, Winter,
  Snowfall).
- **Music sync** as a mood: the lamp follows the music with its own microphone, for example in a Friday-night time
  slot. Other moods switch it off again.
- **More holidays:** Epiphany, Martin Luther King Jr. Day, Presidents' Day, Good Friday, Easter, Mother's Day,
  Memorial Day, Pentecost, Father's Day, Juneteenth, Labor Day and Veterans Day, each on its own date. Hanukkah is
  removed; "Autumn" and "Fall" now name the new Autumn mood instead of Thanksgiving.
- **Cleaner setup:** the Zones and "What counts as dark" sections start collapsed, because their defaults work for
  most rooms.

## 2026.12.6.8

### Mood Lamp (v2026.12.6.8)

- **Test a mood with Run.** Choosing **Run** in the automation's menu plays the mood right away, whatever the
  schedule, and writes what it did to the log: the mood, the brightness, whether zones were used (or why not) and
  what was sent to Zigbee2MQTT.
- **Saving plays the new mood.** After you change the automation and save it, lamps that are on switch to the new mood
  right away instead of at the next schedule change.
- **Docs:** a "Trying a mood" section with the test steps and a minimal example setup.

## 2026.12.6.7

### Mood Lamp (v2026.12.6.7)

- **Fixed: zone moods were never sent.** 2026.12.6.6 skipped every zone command because of a wrong check, so lamps
  with zone support still played whole-lamp colors.
- **Says why zones are off.** When a Floor Lamp T1 in Zigbee2MQTT has no zone support yet, each mood start logs a
  warning that names the lamp and points to the converter steps.
- **Docs:** the converter steps now cover `enable_external_js`, which Zigbee2MQTT 2.11 and newer turn off for new
  installs, and how to check that the converter loaded.

## 2026.12.6.6

### Mood Lamp (v2026.12.6.6)

- **Zones work today.** A Zigbee2MQTT converter file for the Floor Lamp T1 (`zigbee2mqtt/aqara_floor_lamp_t1.js`) adds
  zones, effects and scenes until a Zigbee2MQTT release includes them. Setup is in the Mood Lamp docs.
- **The lamp animates by itself.** With zones, a mood is one command: a still gradient, only the lower zones lit, or
  one of the lamp's own effects in the mood's colors (wave, slow chase, breathing, twinkle, comets). No more
  repainting every few seconds.
- **Zones are found by themselves.** **Use the lamp's zones** is on by default and uses each lamp whose Zigbee2MQTT
  device has a Custom effect entity, so the lamps no longer need picking again as devices. Lamps without zone support
  play whole-lamp colors and get no zone commands (this replaces the 5-second check from 2026.12.6.5).
- **Smooth on the whole lamp.** Moving moods blend from color to color over 6 to 20 seconds instead of hopping:
  Halloween fades through pumpkin orange and purple, Candlelight flickers gently, Party still blends. Mood changes
  fade over 3 seconds by default (was 2).
- **Refined palettes** for Halloween, Sunset, Ocean, Aurora, Christmas and St. Patrick's Day.

## 2026.12.6.5

### Mood Lamp (v2026.12.6.5)

- **Zones fall back to whole-lamp colors.** Zigbee2MQTT releases up to now don't know the Floor Lamp T1's zones and
  logged "No converter available for 'segment_colors'" every second or so. Each mood now checks once that
  Zigbee2MQTT took the zone colors, and if not, plays as whole-lamp colors and logs one warning. Zone support arrives
  in the next Zigbee2MQTT release.
- **Slower zone repaints.** Moving zone moods repaint at most every 2 seconds.

## 2026.12.6.4

### Mood Lamp (v2026.12.6.4)

- **Turns on and off like Adaptive Lights.** The same settings, words and behavior: motion or presence sensors or a
  schedule, up to four time slots (whole slot, only while it's dark, or only if it's dark at the start), days,
  random start and end, end early, and what counts as dark (sun, light sensor or both, with the offline-sensor
  fallback). Each time slot can also play its own mood.
- **Bed sensor:** a mood while you're in bed, off at night once you're in bed, and a night light when you get up.
- **Manual changes:** a lamp switched by hand is left alone for a while (60 minutes by default).
- **Replaced:** the moments from 2026.12.6.3. Automations that used them need setting up again with time slots.

## 2026.12.6.3

### Mood Lamp (v2026.12.6.3)

- **Moments.** Up to six moments, each with its own start (dark, light, a time, sunset or sunrise, something turning
  on, a lamp turned on), mood, brightness, conditions (lamps on or off, time window, days, a yearly date range or
  holidays, someone home) and end (things turning off, light, a time, after a while), then back to the room's mood,
  off or another mood.
- **Up to three own moods**, each with up to five colors, a movement and a speed.
- **Replaced:** the "Getting dark" and "Mood changes" sections. Automations that used them need those set again as
  moments; the light sensor and "Dark for at least" carry over.

## 2026.12.6.2

### Mood Lamp (v2026.12.6.2)

- **No helper needed.** The mood picker is now optional. Choose a **Mood** for the room instead, and the lamps play
  it whenever they are turned on. Getting dark, light and the TV rules work without a picker too.
- The Holiday mood's description now says that it plays today's holiday, so all of December up to the 26th is
  Christmas.

## 2026.12.6

### Mood Lamp (v2026.12.6)

New blueprint for color lamps such as the Aqara Floor Lamp T1. [Docs](docs/Mood-Lamp.md)

- **Moods from a dropdown.** Pick Cozy, Reading, Focus, Sleepy nightlight, Movie night, Candlelight, Sunset, Sunrise,
  Ocean, Aurora, Romance, Rainbow, Party or Off from a dropdown helper, a dashboard, by voice or from another
  automation. Moving moods keep playing until you pick another one or turn the lamps off.
- **Holidays.** Christmas, New Year, Valentine's Day, St. Patrick's Day, Fourth of July, Halloween, Thanksgiving and
  Hanukkah, plus a Holiday option that picks today's. Optionally, your everyday mood turns into the holiday's colors
  on the day.
- **Zones.** With Zigbee2MQTT, moods paint the lamp's 18 zones as gradients, stripes and moving patterns, and the
  lamp's own scenes can be started. Paired through Matter, the lamp plays each mood as one color at a time.
- **Automatic moods.** Turn on with a mood when it gets dark (by light sensor) and off when it gets light, and switch
  moods while something is on, for example Movie night while the TV plays.
- **Your own mood** with three colors, a brightness and a movement.

## 2026.11.29

No changes to the blueprints. The repository now follows the same layout and release process as my other Home Assistant
projects.

- **Versions are now dates.** The next blueprint that changes will show a version such as v2026.12.3 instead of
  v0.16.0. It still sorts after every earlier version.
- **New docs layout.** Each blueprint's page and the general pages (Installation, Troubleshooting, Privacy,
  Development) are listed on the [front page](README.md#documentation). Old `docs/` links have moved to the new
  page names.
- **Licence.** The blueprints are now under the [MIT License](LICENSE).

### Repository

- Checks: ruff and standard-library tests for every blueprint (versions, `source_url`, `min_version`, inputs and
  outside addresses), the docs and the release scripts, run by `scripts/check.sh`.
- CI and releases: Gitea test and release workflows (no actions), and GitHub CI and release workflows that publish
  every tag missing a GitHub release. Actions are pinned by SHA, the Gitea image by digest, ruff by hashes. Every
  workflow switches off telemetry, and a test checks it.
- New CONTRIBUTING.md, CODE_OF_CONDUCT.md (Contributor Covenant 2.1), SECURITY.md, bug report template and
  `.gitignore`. The icon moved to `docs/images/`.

## 0.15.0

### Adaptive Lights (v0.15.0)

- **Restarts no longer turn the lights on.** After a restart the bed and
  presence sensors come back from "unknown", which looked like getting out
  of bed (or walking in), so the lights came on. Only a real change from
  occupied to empty now counts as getting up.
- **Getting up needs presence too** (new, in the Bed section): getting out
  of bed turns lights on only if a presence sensor also sees you. At
  night, presence alone turns on the night light only within 2 minutes of
  getting out of bed. Off by default.
- **Out of bed for** (new, in the Bed section): how long the bed must read
  empty before it counts as getting up. 3 seconds by default, as before.

## 0.14.0

### Zigbee2MQTT Button (v0.14.0)

- **3-button remotes** such as the MOES 3-key scene switch now work. Turn
  on **Use buttons 2 and 3** to get single, double and hold actions for
  buttons 2 and 3. The existing actions are for button 1. Single buttons
  such as the Third Reality smart button work as before, with no change
  needed to existing automations.

## 0.13.2

### Adaptive Lights (v0.13.2)

- **End early when any of these turn on** no longer ends a slot after a
  restart. A restart gives every sensor a fresh "off", which looked like
  someone had been in bed since the slot started, so the slot ended
  without anyone getting in bed and the lights never came on. An "off"
  within 5 minutes of the automation starting up is now ignored. Getting
  into bed during the slot still ends it, as before.

## 0.13.1

### Bathroom Fan (v0.13.1)

- **Pause after manual changes** no longer leaves the fan on for good. If
  the fan should have turned off during the pause, it now turns off when
  the pause ends, as long as the room is still dry and nobody has switched
  the fan again. Before, the turn-off was skipped and never retried, so a
  long pause on a fan/light combo kept it on until someone switched it off.

## 0.13.0

### Curtains (v0.13.0)

- **Use a bed sensor** (new Bed section): in the morning the curtains open
  once it's bright *and* you've been up for **Open after being up for**
  (10 minutes by default), so there's no wake-up time to keep up to date.
  **Close when you get into bed** closes any open curtain if it's dark.
- **Keep changes you make yourself** (on by default): curtains you open or
  close by hand stay that way until the next morning open or evening
  close. Before, the 15-minute re-check undid them, for example closing
  curtains you opened at night within 15 minutes.
- **Move up to this much later** (new Timing section): a random delay each
  day, so the curtains don't move at exactly the same moment.
- A gloomy morning can no longer close and reopen the curtains: while the
  morning wants them open, the evening side doesn't close them.
- The sun no longer wakes the automation when its side is turned off.

## 0.12.0

### Adaptive Lights (v0.12.0)

- Time slots can start and end at a **random time**: **Start and end up
  to this much later** picks a new delay each day, from 0 to the minutes
  you set, and moves both From and Until by it.
- **End early when any of these turn on:** for example a bed sensor. The
  slot ends for the night once you're in bed, even if you get up again.
- New **Lights on** choice **Only if it's dark at the start, until it's
  bright**: the lights come on only in the first 15 minutes of the slot,
  so a light morning leaves them off, and they turn off once it's bright.
- These all keep the no-toggling safeguard: a slot never asks for on and
  off at the same time.

## 0.11.0

### Adaptive Lights (v0.11.0)

- New **Bed** section, turned on with **Use a bed sensor**:
  - **In bed:** only the **Bed and night lights** stay on, no brighter than
    **Brightness in bed**. The other lights turn off, and the automation
    doesn't turn lights on while you're in bed.
  - Optional **Turn off after being in bed for** a set time.
  - **At night** (Night starts until Night ends): getting up turns on only
    the bed lights at **Night light brightness**, and getting back into
    bed turns everything off.
  - **Gentle start:** after you get out of bed in the morning, all lights
    start at a low level for a while, then go to their normal level.
- New **Full daytime brightness in the morning** (Brightness and color):
  until midday, lights use the daytime brightness and color instead of
  following the sun, so mornings are bright and evenings stay dim.
- Quiet hours can be turned off by setting the same start and end time.
- Fixed: with **Follow the time of day** off, fading to a time slot's
  brightness also sent a color, which some lights don't support.

## 0.10.0

### Adaptive Lights (v0.10.0)

- **Time slots** replace the single "Lights should be on" rule. A light
  can now follow up to four time slots, for example on from 06:00 to
  08:30, then on at dusk and off at 22:00. You see one slot at a time;
  **Add another time slot** shows the next one.
- Each slot has its own From and Until (the same time means all day),
  **Lights on** for the whole slot or only while it's dark, its own
  **Days**, and an optional **Brightness** for while that slot is on.
- New section **What counts as dark**: the sun is down, the light sensor
  says dark, or both. The light sensor settings moved here.
- A slot's Days are the days it starts on, so an overnight slot runs into
  the next morning even if that day is unchecked.
- Lights are on while any slot says on and off once none does, so the
  no-toggling safeguard still holds for any mix of slots.
- **Breaking:** the old rule list is gone. After re-importing, open each
  Adaptive Lights automation and set its time slots and what counts as
  dark. Slot 1 keeps your From, Until and Days.

## 0.9.1

### Adaptive Lights (v0.9.1)

- At the end of **Never turn off during set hours**, schedule-only lights
  now turn off only if the schedule says off. Before, they turned off and
  then came back on at the next 5-minute re-check.
- Unchecked **Days** now only stop the lights turning on. Turning off
  still works, so lights on from the night before are no longer left on
  all through an unchecked day.
- A restart no longer looks like someone switching the lights by hand.
  Light changes in the first 5 minutes after Home Assistant starts (or
  automations reload) don't start the manual-change pause.
- A light reading must stay dark or bright for 2 minutes before it
  switches the lights. **Bright above** is always treated as at least
  1.5 × **Dark below**, so a passing cloud doesn't flicker the lights.

## 0.9.0

### Adaptive Lights (v0.9.0)

- Fixed lights turning on and off every 5 minutes after the end time. With
  "Between set times, or when the sun is down and the room is dark" (and
  "Between set times, when the sun is down, or when the room is dark"),
  on a dark evening the end time said off while the dark said on, so each
  5-minute re-check undid the last one. These rules now keep the lights on
  while any part says on, and turn them off only once every part says off.
- New safeguard: the automation never asks for on and off at the same
  time, whatever the settings, so it can't toggle the lights back and
  forth. "Bright above" set at or below "Dark below" no longer counts as
  both dark and bright.
- New rule **Between set times, once it's dark (light sensor)**: for
  example on at dusk, off at 22:00. Lights come on when it gets dark after
  From, go off at Until, and stay off until From the next day. If the
  light sensor is offline, the sun is used instead (when that setting is
  on).

## 0.8.2

### Adaptive Lights (v0.8.2)

- Undoes the 0.8.1 change. **Wait before turning back on after turning
  off** is removed, and presence turns the lights on straight away again,
  as in 0.8.0.

## 0.8.1

### Adaptive Lights (v0.8.1)

- Lights no longer turn straight back on after turning off when nobody is
  there. Some cameras and sensors see the lights going off as motion. New
  setting under Presence: **Wait before turning back on after turning
  off** (default 15 seconds). After the automation turns the lights off,
  new presence waits until this ends, and the lights only come back on if
  someone is still there. The 5-minute re-check waits too. Turning lights
  off by hand works as before.

## 0.8.0

Safety fixes from a security review.

### Lawn Watering (v0.8.0)

- Every stop is now checked. After the stop button is pressed, every zone
  must read off within a minute. If one doesn't, it is switched off
  directly. If water may still be running after that, you get a critical
  alert on your phones (it sounds even in silent mode) and a notification
  in Home Assistant. This alert is always sent, whatever "Notify about" is
  set to.
- Before each zone, it now checks again for a watering ban, cold and the
  controller being offline, not only for rain. Any of these ends the cycle.
- **Check after re-importing:** "Other notify actions" (a text box) is
  replaced by **Other notification targets**, a picker for notify
  entities. If you had typed names there, pick them again. Phones are
  unchanged.

### Indoor Air (v0.8.0)

- The boost and fallback speeds are checked against the speeds your
  thermostat offers (upper and lower case don't matter), and each change
  is checked to have taken effect. If not, you get a notification in Home
  Assistant, and on your phone if one is set, listing the speeds it does
  have, instead of the automation assuming the fan changed. This also
  covers putting the fan back after a restart.
- If a boost can't start, a system it switched to fan only is turned back
  off.

### Docs

- New "Good to know" notes: your own actions run with full automation
  rights, debug logging writes entity IDs to the log, and how to stay on a
  fixed release.

## 0.7.1

### Bathroom Fan (v0.7.1)

- Fixed: since 0.7.0 the fan never switched on or off. Shower detection,
  high humidity and the turn-off rules all decided correctly, then skipped
  switching the fan. The humidifier was affected the same way. Your own
  actions still ran. Re-import the blueprint to get the fix; no settings
  change.

## 0.7.0

### Bathroom Fan (v0.7.0)

- The fan picked at the top is now what gets switched. Shower detection,
  high humidity and turning off each have a choice: switch the fan, switch
  it and run your own actions, or only run your own actions (for example
  to turn on the AC instead). Your actions only show when you pick a
  choice that uses them.
- The humidifier works the same way. Pick it at the top of its section.
- Check after re-importing: the default is to switch the fan. If your
  actions did more than turn the fan on or off, pick "… and run my
  actions" or "Only run my own actions" where needed.

## 0.6.1

- Fixed: release 0.6.0 also raised the version shown on the five
  blueprints that didn't change. Adaptive Lights, Indoor Air, Curtains,
  Lawn Watering and Zigbee2MQTT Button show v0.5.0 again; their content is
  identical to 0.5.0. Bathroom Fan stays at v0.6.0.
- From now on, a blueprint's version only goes up in releases that change
  it (see [docs](docs/Development.md#versions)).

## 0.6.0

### Bathroom Fan

- **Humidity elsewhere in the house** moved to the top, next to the room's
  sensor, with its difference setting. It now helps everywhere, not just
  for high humidity:
  - **Shower detection:** a jump only counts if the room also ends up at
    least the difference above the house, so a rise the whole house shares
    isn't taken for a shower.
  - **Turning off after a shower:** the fan turns off as soon as the room
    is back within the difference minus the buffer of the house, instead
    of waiting for the high-humidity rule (which only ran with high
    humidity turned on).
  - High humidity works as before.

## 0.5.0

Every blueprint has been reworked so it's quicker to set up. Input keys
are unchanged unless listed under "Check after re-importing", so existing
automations keep their settings.

### All blueprints

- New names, all in the form "Subject – What it does":
  - Adaptive Light Controller → **Adaptive Lights – Automatic Room Lighting**
  - Humidity Automation → **Bathroom Fan – Humidity and Shower Control**
  - Indoor Air Helper → **Indoor Air – HVAC Fan Boost**
  - Curtains – Morning Open / Night Close → **Curtains – Morning Open and
    Evening Close**
  - Z2M Button → **Zigbee2MQTT Button – Single, Double, Hold and Release**
  - Yardian – Fail-safe Lawn Watering → **Lawn Watering – Yardian
    Fail-safe Schedule**
- Every setting and section has a short, plain-language name and
  description, following the new [writing and layout guide](docs/Writing-Style.md).
- Same layout everywhere. The first section covers what you have and what
  you want it to do. Each feature then gets its own section, shown only
  when the feature is on. Tuning and Advanced sections come last and start
  collapsed.
- Units are shown on the number settings (%, minutes, lx, K, °).

### Adaptive Lights

- Setup is now three questions: which lights, sensors or a schedule, and
  when the lights should be on. Only the settings for your answers show.
- The "Lights should be on" rule alone decides whether time, sun or light
  sensor count. The separate **Use Time Window**, **Use Sun Position** and
  **Use Brightness Sensor** switches are gone.
- New rule: **Any time someone is there**, for presence-only rooms such as a
  hallway or closet.
- Exceptions (media, "don't turn on/off while", hours it never turns off)
  and manual changes now have their own collapsed sections.

### Bathroom Fan

- One switch each for showers, high humidity and the humidifier, at the
  top. Each one's section appears only when it's on.

### Curtains

- New **Open when** / **Close when** choice per side: light sensor or sun
  (whichever is first), the sun, or the light sensor. This replaces **Also
  Trigger On Sun Elevation**. The light sensor settings only show when a
  sensor is part of the choice.

### Indoor Air

- The four "Watch …" switches are at the top. Each pollutant's section
  appears only when it's on.

### Lawn Watering

- New **Skip watering for weather** and **Follow local watering rules**
  switches (both on by default) show or hide those sections.

### Check after re-importing

- **Adaptive Lights:** if you had turned off Use Time Window, Use Sun
  Position or Use Brightness Sensor, pick the "Lights should be on" rule
  that matches what you want. The rule is now the only switch. Minimum
  light level to keep lights on now only applies with a rule that uses the
  light sensor.
- **Curtains:** if you had turned off **Also Trigger On Sun Elevation**,
  set **Open when** / **Close when** to "The light sensor reads …".

## 0.4.0

### All blueprints

- The version now shows in Home Assistant: in each blueprint's name (for
  example "Indoor Air Helper · v0.4.0") and at the top of its description,
  with a link to this changelog. After **Re-import blueprint** you can see
  which version you have.

### Humidity Automation

- Added **Turn Off Once Humidity Stops Falling** (default on) and **Stopped
  Falling After** (default 10 min). After the automation turns the fan on
  for a shower or high humidity, it waits for humidity to peak and fall,
  then turns the fan off once readings stop changing. A room that settles
  above the High Humidity Level (door open, humid day) no longer leaves the
  fan on. With the Fan Entity set, it only turns off a fan it turned on.
- Fixed: a humidity sensor dropping out and coming back re-armed "back to
  normal" and ran the off actions 5 minutes later, even with humidity
  unchanged. With a light/fan combo this could switch off a light someone
  was using. Only a real reading can trigger the off actions now (low side
  too).
- **How Fast the Rise Must Happen** now defaults to 5 minutes (was 2). Many
  sensors report only every one to two minutes, so 2 minutes often covered
  a single reading.
- The fan entity and the off actions moved to a new **Fan and turning it
  off** group, because shower detection and the high side both use them.
  "What To Do When Humidity Is Back to Normal" now always shows, so it works
  with shower detection alone. Input names are unchanged.

## 0.3.0

Built for Home Assistant 2026.11. Older versions are no longer supported.

### All blueprints

- **Breaking:** every blueprint now needs Home Assistant 2026.11 or newer
  (`min_version: 2026.11.0`). Adaptive Light Controller had no minimum
  before.
- Settings that only matter when another one is on are hidden until then,
  using the new conditional inputs in 2026.11. A hidden setting goes back
  to its default. Every hidden setting was already ignored in that case,
  so existing automations behave the same.
- Entity and device pickers use the current `filter:` form.
- Added `author` to each blueprint.
- Added the repo icon (`brand/icon.svg`, with `icon.png` at 256 px and
  `icon@2x.png` at 512 px) and shown it on the front page.

### Adaptive Light Controller

- Hidden until they apply: Time Window times, Lux ON/OFF thresholds and the
  dead-sensor sun fallback, all Circadian settings, Media Player Entities,
  OFF Block Window times, and the Manual Override direction and duration.
  The lux sensor and Treat Lux Sensor As Dead After always show, because
  Minimum Lux to Keep ON uses them too.
- The own-clock check for manual override now only counts the Time Window,
  Quiet Hours and OFF Block Window times that are turned on.
- Removed the fallback for the old `auto` Ambient Logic Preset value. An
  automation still set to `auto` must pick a preset again.

### Curtains – Morning Open / Night Close

- Settings are grouped into Curtains, Evening close, Morning open and
  Protections. The Evening and Morning groups hide when that side is off,
  and each failsafe time hides until its failsafe is on.

### Indoor Air Helper (HVAC)

- Each pollutant's sensors and limit hide until it is turned on. Fallback
  Fan Speed and Finish a Boost Cut Short by a Restart hide when Return Fan
  Afterwards is off. Switch to Fan Only hides unless When to Boost is
  "Any time".

### Humidity Automation

- Settings are grouped into Sensor, High humidity, Low humidity, Shower
  detection, Manual override protection and Debugging, and each side's
  settings hide until it is turned on. The fan entity for manual override
  always shows, because shower detection uses it too.
- The humidity and ambient sensor pickers only list humidity sensors.

### Yardian – Fail-safe Lawn Watering

- Finish This Long Before Sunrise shows only in sunrise mode, and Fixed
  Start Time only in fixed mode.

## 0.2.1

### Indoor Air Helper (HVAC)

- Fixed: Home Assistant 2026.11 refused to load the blueprint ("expected str
  at …supported_features[0][0]. Got None"). The thermostat picker no longer
  filters on fan-mode support, so it lists every thermostat.

## 0.2.0

### Adaptive Light Controller

- Added **Treat Lux Sensor As Dead After** (default 30 min) and **Use Sun
  Position When the Lux Sensor Is Dead** (default on). A lux sensor that
  stops reporting no longer leaves the lights on all day or off all night.
- Minimum Lux to Keep ON ignores a dead sensor.
- Fixed: lights switched by Self-Healing or a configured time were treated
  as a manual change, blocking the next automatic ON/OFF for the Override
  Duration.
- Debug log shows `lux_ok`, `lux_use_sun` and `lux_value`.

### Curtains – Morning Open / Night Close

- Fixed: the morning branch had no end time, so the 15-minute check could
  open the curtains in the evening or at night (right after the evening
  failsafe closed them) whenever the sensor read bright. New input
  **Latest Allowed Time** (default 12:00).
- Fixed: an empty illuminance sensor made the "is it dark" check pass on
  every run. Sensors are now truly optional.
- Added **Treat Sensor As Dead After** (default 30 min): a sensor that stops
  reporting is ignored and the sun takes over.
- Added **Ignore Readings That Don't Match the Sun** (default on).
- Overlapping runs are dropped quietly instead of logging a warning.

### Humidity Automation

- Fixed: "must stay high / normal for N minutes" only compared the reading at
  the start and end of the wait. It now uses the triggers' own `for:`, so the
  value has to stay there the whole time.
- Fixed: every reading started its own delayed run; a sensor reporting every
  few seconds hit the 10-run limit and filled the log with warnings.
- Fixed: shower detection only compared two consecutive readings, so sensors
  that report in small steps never registered a shower.
- The fan now switches when humidity crosses into high / normal, instead of
  being re-sent on every reading. A one-off check runs after a restart.

### Z2M Button

- Moved to the current `triggers:` / `actions:` syntax (needs Home Assistant
  2024.10 or newer). No change in behaviour.

### Indoor Air Helper (HVAC)

- Fixed: a restart in the middle of a boost left the fan on the boost speed
  for good. New input **Finish a Boost Cut Short by a Restart** (default on).

## 0.1.0

- Imported the existing blueprints: Adaptive Light Controller, Curtains –
  Morning Open / Night Close, Indoor Air Helper (HVAC), Humidity Automation,
  Z2M Button and Yardian – Fail-safe Lawn Watering.
- Added `source_url` to each blueprint so **Re-import blueprint** works.
