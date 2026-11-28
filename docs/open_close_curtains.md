# Curtains – Morning Open and Evening Close

Opens curtains in the morning and closes them in the evening. Either side
can be turned off.

## Setting it up

1. **Curtains:** pick the curtains and turn on "Open in the morning" and/or
   "Close in the evening". **Keep changes you make yourself** is on by
   default. Turn on **Use a bed sensor** if you have one.
2. In **Morning** and **Evening**, choose what decides it:
   - **It gets bright / dark (light sensor or sun, whichever is first)**
   - **The sun rises / sets**
   - **The light sensor reads bright / dark**

   The light sensor settings only appear when a sensor is part of the
   choice.
3. Optionally set **Not before** and **Not after** for the morning, and a
   time by which the curtains always open or close.

## Bed sensor

With **Use a bed sensor** on:

- **In the morning** the curtains open once it's bright *and* you've been
  out of bed for **Open after being up for** (10 minutes by default), so a
  short trip out of bed at night doesn't open them. If nobody slept in the
  bed, they open as soon as it's bright. **Not before** still applies, so
  set it early (for example 06:00) as a safety limit, and set **Not after**
  to the latest you'd get up.
- **Close when you get into bed:** if it's dark and any curtain is open,
  getting into bed closes them, even ones you opened yourself.

## Keep changes you make yourself

If you open or close the curtains yourself, the automation leaves them
that way until its next morning open or evening close. The 15-minute
re-check and the **Close by** / **Open by** times won't undo it. A curtain
that bounces back right after the automation moved it (a stalled motor)
is still retried.

The morning starts at **Not before** and the evening at **Not after**.
After a Home Assistant restart, the catch-up check also leaves
your changes alone.

## Random delay (Timing, collapsed)

**Move up to this much later** waits a random amount each day, from 0 to
the minutes you set, before opening or closing for light or the sun. The
morning and evening each get their own amount. Getting up, getting into
bed, the catch-up after a restart, and the **Open by** / **Close by** times
are never delayed.

## How it decides

Every time it runs, it re-reads the sensor and the sun and decides from
what they say now. In the morning it only opens between **Not before** and
**Not after**. While the morning wants the curtains open, the evening side
never closes them, so a gloomy morning can't close and reopen them over
and over.

## Reliability (collapsed)

- **Catch up after Home Assistant restarts**, and **Re-check every 15
  minutes**: catch anything that was missed. Neither does anything if the
  curtains are already right.
- **Treat a light sensor as offline after:** Home Assistant keeps showing a
  sensor's last value after it stops reporting. Past this time it's
  ignored and the sun is used instead.
- **Ignore light readings that don't match the sun:** never closes for
  "dark" in full daylight or opens for "bright" at night.

## If the curtains move the wrong way

The blueprint only calls open and close and reads the curtain's open or
closed state. If pressing **Open** in Home Assistant closes the curtain, fix
that on the device first (in Zigbee2MQTT: the device's *Settings
(specific)* → `invert_cover`, or the motor's direction setting).
