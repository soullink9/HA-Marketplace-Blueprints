# Installation

**Needs:** Home Assistant 2026.11 or newer. Home Assistant must be able to reach `github.com` when you import or
re-import a blueprint. Lawn Watering also needs the Yardian Local integration, Zigbee2MQTT Button needs
Zigbee2MQTT through MQTT, and Mood Lamp needs Zigbee2MQTT only for a lamp's zones and effects.

Every blueprint sets this as its `min_version`, so older versions refuse to import it with a clear message. The
blueprints are built only for the current Home Assistant release, so this minimum goes up when a release uses a newer
Home Assistant feature.

Blueprints are not part of the Home Assistant Marketplace, which covers integrations, cards, themes and templates.
They are imported from their link instead, and nothing needs a restart.

## Importing

Use the **Import blueprint** button for the blueprint on the [front page](../README.md), or in Home Assistant go to
**Settings → Automations & scenes → Blueprints → Import blueprint** and paste the GitHub link to the blueprint's
`.yaml` file. Home Assistant saves it under `blueprints/automation/soullink9/`.

Then open the blueprint and choose **Create automation**. You can create as many automations from one blueprint as
you like, for example one per room.

## Settings that only show when they apply

Each blueprint starts with what you have and what you want it to do. Sections and settings for a feature only appear
once you turn that feature on, so you only see what applies to you. A hidden setting goes back to its default and is
ignored, so turning a feature off and on again resets its settings to the defaults.

## Updating

Every blueprint has a `source_url`, so Home Assistant knows where it came from. To update:
**Settings → Automations & scenes → Blueprints**, open the ⋮ menu on the blueprint and choose
**Re-import blueprint**. Automations that use it pick up the new version after the re-import; their settings are
kept.

If a release adds a new setting, it always has a default, so existing automations keep working without being edited.
Read the [changelog](../CHANGELOG.md) first: a change you need to act on is marked **Breaking:**.

Each blueprint shows its version in its name in Home Assistant (for example
"Bathroom Fan – Humidity and Shower Control · v2026.12.22") and at the top of its description, so after a re-import you
can see which version you have. A blueprint's version only goes up when that blueprint changes (see
[Development](Development.md#versions)).

### Staying on a fixed version

**Re-import blueprint** always fetches the newest copy from the `main` branch. To stay on a fixed version, import from
a release tag instead, for example `…/blob/v2026.11.29/blueprints/…`, and re-import from the next tag after reading
the changelog.

### Moving an existing copy over to GitHub updates

If you already have a copy saved by hand (for example under `blueprints/automation/soullink/`), replace that file's
contents with the version from this repository once. It then carries the `source_url`, and **Re-import blueprint**
works on it from then on. The file path stays the same, so the automations using it don't need to change.

## Removing

Delete the automations made from the blueprint first (**Settings → Automations & scenes**), then delete the
blueprint itself from the ⋮ menu under **Blueprints**. Home Assistant refuses to delete a blueprint that automations
still use.
