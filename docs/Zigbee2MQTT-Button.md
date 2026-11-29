# Zigbee2MQTT Button – Single, Double, Hold and Release

Runs your actions for each kind of press on a Zigbee2MQTT button.

## Setting it up

Pick the button, then fill in the actions you want. Leave any press type
empty to ignore it.

For a remote with 3 buttons (for example the MOES 3-key scene switch),
turn on **Use buttons 2 and 3**. The first actions are then for button 1,
and a section for each of buttons 2 and 3 appears. 3-button remotes don't
send a release, so **Release after hold** is hidden.

Tested with the Third Reality smart button (single, double, hold and
release) and the MOES 3-key scene switch (single, double and hold on each
button).

## Notes

- Your actions run with the same rights as any automation. Only paste
  actions you understand, from a source you trust.

- Zigbee2MQTT learns each press type the first time the button sends it,
  so after pairing, press each type once.
- Buttons that use other action names (for example `on`, `off`,
  `brightness_move_up`) aren't covered. Single buttons need to send
  `single`, `double`, `hold` or `release`; 3-button remotes `1_single`
  through `3_hold`.
- Under **Advanced**, "When pressed again while running" defaults to
  **Start over**, so a new press cancels a run still in progress (useful
  for "hold to dim, release to stop").
