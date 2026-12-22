# Adaptive Lights – Automatic Room Lighting

One automation per room. You answer three questions, and only the settings
for your answers are shown.

## Setting it up

1. **Lights:** pick the room's lights, then choose how they turn on and off:
   - **Motion or presence sensors:** lights come on when someone is there
     (and the schedule allows it), and go off once nobody has been there
     for the time you set.
   - **A schedule only:** lights simply follow the schedule.
2. **Presence** (sensors only): pick the sensors and how long the room must
   be empty before the lights go off.
3. **When lights should be on:** set the first time slot. Use **Add
   another time slot** to show the next one, up to four. Each slot has:
   - **From** and **Until**. Until can be after midnight. The same time
     for both means all day.
   - **Lights on:** for the whole time slot, or only while it's dark.
   - **Days** the slot starts on. A slot that runs past midnight still
     ends the next morning.
   - **Brightness:** 0 follows the Brightness and color settings; any
     other value is used while this slot keeps the lights on.
   - **Start and end up to this much later:** a random delay, different
     each day, so the lights don't switch at the same minute every day.
     It needs **Re-check every 5 minutes** (on by default), and the
     actual time lands on the next 5-minute mark.
   - **End early when any of these turn on:** for example a bed sensor.
     The slot is over for the night once you're in bed, even if you get
     up again. In a slot set to "Only while it's dark", a nap before the
     lights have come on doesn't count: they come on at dark, or within
     5 minutes of getting up if it's already dark. A restart of Home
     Assistant doesn't count as getting out of bed.
4. **What counts as dark:** the sun is down, the light sensor says dark,
   or both. Only slots set to "Only while it's dark" use it.

Lights are on while any time slot says on, and go off once none does.

That's a working setup. Everything below is optional and collapsed.

## Common setups

- **Hallway or closet light:** presence sensors, one slot from 00:00 until
  00:00 (all day), for the whole time slot.
- **Living room in the evening:** presence sensors, one all-day slot, only
  while it's dark (the sun is down).
- **Porch light:** schedule only, one all-day slot, only while it's dark.
- **Night light:** schedule only, one slot, for example 21:00 until 06:00,
  for the whole time slot.
- **Yard or string lights, on in the morning and again from dusk to
  bedtime:** schedule only, two slots:
  - Slot 1: 06:00 until 08:30, for the whole time slot.
  - Slot 2: 15:00 until 22:00, only while it's dark, with a light sensor
    or the sun as "dark".

  They're on from 06:00 to 08:30, come on when it gets dark after 15:00,
  and go off at 22:00. For the morning, "Only if it's dark at the start,
  until it's bright" turns them on only if it's still dark at From and
  off once it's light. Add a random delay so they don't switch at the
  same minute every day, and your bed sensor under "End early" to turn
  them off when you go to bed.

## Bed sensor

Turn on **Use a bed sensor** in the first section. Then:

- **In bed:** only the **Bed and night lights** stay on, no brighter than
  **Brightness in bed**. The others turn off. Nothing turns on by itself
  while you're in bed. **Turn off after being in bed for** turns them off
  after a while (0 = leave it to you).
- **At night** (between **Night starts** and **Night ends**): getting up
  turns on only the bed lights at **Night light brightness**, warm.
  Getting back into bed turns everything off.
- **In the morning:** after you get out of bed, all lights start at
  **Brightness after getting up in the morning** for **Gentle start
  lasts**, then fade to their normal level.

The bed sensor must be occupied for 3 seconds, and empty for **Out of
bed for** (3 seconds by default), to count, so turning over doesn't
switch the lights. A sensor coming back after a restart doesn't count as
getting in or out of bed.

With presence sensors, turn on **Getting up needs presence too** so a
flaky bed sensor alone can't turn the lights on. Getting out of bed then
turns lights on only while a presence sensor sees someone. At night,
presence alone turns on the night light only within 2 minutes of getting
out of bed, so moving in your sleep doesn't. The trade-off: coming back
into the bedroom later at night doesn't turn the night light on. Pick the bulbs themselves under
**Lights**, not a group that holds them, so the bed lights can stay on
while the others turn off.

For bright mornings and dim evenings without set times, turn on **Full
daytime brightness in the morning** under Brightness and color.

## Optional sections

- **Brightness and color:** bright and cool at midday, dim and warm after
  sunset, with quiet hours that stay dim even after an early sunrise.
  Lights that are already on fade slowly to match.
- **Manual changes:** after someone switches a light by hand, the
  automation leaves it alone for a while.
- **Exceptions:** don't change the lights while media is playing, don't turn
  on or off while certain sensors are on (for example "in bed"), or never
  turn off during set hours.
- **Advanced:** the 5-minute re-check and debug logging.

## How slots combine

Each slot is on inside its times (and only while it's dark, if set that
way). A dark-only slot turns off when it gets bright or at Until. Lights
stay on while any slot is on, so overlapping slots simply join up.

The automation never asks for on and off at the same time, so it can't
toggle the lights back and forth, whatever the settings. Between "Dark
below" and "Bright above" a dark-only slot is neither on nor off, and the
lights stay as they are.

A light reading must stay dark or bright for 2 minutes before it switches
the lights, and "Bright above" is always at least 1.5 × "Dark below", so a
passing cloud doesn't flicker them.

A slot's **Days** are the days it starts on. A slot from 18:00 until 06:00
with only Sunday checked runs Sunday evening until Monday 06:00.

## When the light sensor goes offline

Home Assistant keeps showing a sensor's last value after it stops
reporting. A light sensor that hasn't reported for **Treat the light
sensor as offline after** (default 30 minutes) is ignored, and with **Use
the sun while the light sensor is offline** on, the sun takes its place.

## Manual changes and the automation's own timers

A change with no automation behind it looks manual (physical switches look
like this). The automation's own timed runs look the same, so a change in
the first 10 seconds of a 5-minute mark, or of any time slot's From or
Until, is treated as the automation's own.

After a restart, every light looks freshly changed. Changes in the first 5
minutes after Home Assistant starts (or automations reload) aren't counted
as manual, so a restart doesn't start the pause.

## Troubleshooting

Turn on **Debug logging** under Advanced. Each run writes one line to
**Settings → System → Logs** with every check, so you can see why it did or
didn't act. The lines include entity IDs and states, so turn it off when
you're done and check the log before sharing it.

## Only lights

To control a plain switch, wrap it first: **Settings → Devices & services →
Helpers → Create helper → Switch as X → Light**.
