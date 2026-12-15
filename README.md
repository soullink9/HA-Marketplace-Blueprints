# Disclosure

> This project was primarily created for personal use and for my family. While I may provide updates, they are not
> guaranteed. However, if you've stumbled upon this and find it interesting, feel free to download and use it. I
> had a great time building this and hope you enjoy it.
>
> Note: Built with the assistance of Claude.ai. I'm putting it here now so you don't have to hunt for it below.

<p align="center">
  <img src="docs/images/logo.png" alt="soullink9 logo" width="200">
</p>

# Home Assistant Blueprints

Ready-made automation blueprints for Home Assistant: room lighting, mood lamps, curtains, bathroom and HVAC fans,
Zigbee2MQTT buttons and lawn watering. They are for Home Assistant users who want these automations without writing YAML. Each
one imports with one click and updates later with **Re-import blueprint**.

## Blueprints

- **Adaptive Lights – Automatic Room Lighting.** Turns a room's lights on and off with presence sensors or a schedule, and can match brightness and color to the time of day. [Docs](docs/Adaptive-Lights.md)

  [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fsoullink9%2FHA-Marketplace-Blueprints%2Fblob%2Fmain%2Fblueprints%2Fadaptive_light_controller%2Fadaptive_light_controller.yaml)

- **Mood Lamp – Scenes, Parties and Holidays.** Plays 60 moods on color lamps, from a sleepy night light to a party, music sync or the holidays, turned on and off like Adaptive Lights (time slots, darkness, presence, bed sensor) with a mood for each time slot, or picked from a dropdown. Made for the Aqara Floor Lamp T1, including its 18 zones and built-in effects through Zigbee2MQTT. [Docs](docs/Mood-Lamp.md)

  [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fsoullink9%2FHA-Marketplace-Blueprints%2Fblob%2Fmain%2Fblueprints%2Fmood_lamp%2Fmood_lamp.yaml)

- **Curtains – Morning Open and Evening Close.** Opens curtains in the morning and closes them in the evening, using a light sensor, the sun, or both. [Docs](docs/Curtains.md)

  [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fsoullink9%2FHA-Marketplace-Blueprints%2Fblob%2Fmain%2Fblueprints%2Fopen_close_curtains%2Fopen_close_curtains.yaml)

- **Indoor Air – HVAC Fan Boost.** Boosts the HVAC fan when CO₂, humidity, VOCs or PM2.5 get too high, then puts the fan back once the air is clean. [Docs](docs/Indoor-Air.md)

  [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fsoullink9%2FHA-Marketplace-Blueprints%2Fblob%2Fmain%2Fblueprints%2Fhvac_indoor_air_helper%2Fhvac_indoor_air_helper.yaml)

- **Bathroom Fan – Humidity and Shower Control.** Runs the bathroom fan when you shower or the air gets humid, and turns it off once the room has dried out. [Docs](docs/Bathroom-Fan.md)

  [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fsoullink9%2FHA-Marketplace-Blueprints%2Fblob%2Fmain%2Fblueprints%2Fhumidity_control%2Fhumidity_control.yaml)

- **Zigbee2MQTT Button – Single, Double, Hold and Release.** Runs your actions when a Zigbee2MQTT button is pressed once, pressed twice, held or released. Works with single buttons and 3-button remotes. [Docs](docs/Zigbee2MQTT-Button.md)

  [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fsoullink9%2FHA-Marketplace-Blueprints%2Fblob%2Fmain%2Fblueprints%2Fz2m_button%2Fz2m_button.yaml)

- **Lawn Watering – Yardian Fail-safe Schedule.** Waters Yardian zones one at a time before sunrise or at a set time, and skips days with rain, frost or local restrictions. Needs the Yardian Local integration. [Docs](docs/Lawn-Watering.md)

  [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fsoullink9%2FHA-Marketplace-Blueprints%2Fblob%2Fmain%2Fblueprints%2Fyardian_lawn_schedule%2Fyardian_lawn_schedule.yaml)

Setup and settings are done entirely in the UI, with no YAML, API keys or extra packages. Settings for a feature
only appear once you turn that feature on.

Imported blueprints appear under **Settings → Automations & scenes → Blueprints**, and you create an automation from
each one as many times as you need (one per room, for example). This is a hobby project: I run every blueprint in my
own home before it is published, but they are shared as-is, with no warranty. Read what a blueprint does before you
point it at your lights, HVAC or water.

## Install

**Needs:** Home Assistant 2026.11 or newer.

1. **Import.** Press the **Import blueprint** button for the blueprint above, or in Home Assistant go to
   **Settings → Automations & scenes → Blueprints → Import blueprint** and paste the link to its `.yaml` file.
2. **Create an automation.** Open the blueprint and choose **Create automation**.
3. **Configure.** Pick your devices and turn on the features you want; each blueprint's page below explains its
   settings. To update later, use **Re-import blueprint** (see [Installation](docs/Installation.md)).

## Documentation

The other pages here cover everything else:

| Page | What's in it |
|---|---|
| [Installation](docs/Installation.md) | Needs, importing, updating, pinning to a release, moving an old copy over, removing |
| [Adaptive Lights](docs/Adaptive-Lights.md) | Automatic room lighting: presence, schedules, time slots, bed sensor, brightness and color |
| [Mood Lamp](docs/Mood-Lamp.md) | Moods, parties and holidays on color lamps, time slots with a mood each, bed sensor, zones through Zigbee2MQTT |
| [Curtains](docs/Curtains.md) | Morning open and evening close by light, sun and bed sensor |
| [Indoor Air](docs/Indoor-Air.md) | HVAC fan boost on CO₂, humidity, VOCs or PM2.5 |
| [Bathroom Fan](docs/Bathroom-Fan.md) | Shower detection and humidity control for a bathroom fan |
| [Zigbee2MQTT Button](docs/Zigbee2MQTT-Button.md) | Single, double, hold and release actions, single buttons and 3-button remotes |
| [Lawn Watering](docs/Lawn-Watering.md) | Yardian fail-safe watering schedule with rain, frost and restriction checks |
| [Troubleshooting](docs/Troubleshooting.md) | Automation traces, debug logging, common questions |
| [Privacy](docs/Privacy.md) | What the blueprints send and where, telemetry, security |
| [Development](docs/Development.md) | File layout, versions, checks, tests and releases |
| [Writing Style](docs/Writing-Style.md) | How blueprint names, settings and descriptions are written |

## Privacy and Security

No accounts, no API keys and no tracking. The blueprints run inside your own Home Assistant and contact nothing
outside it themselves; they only control the devices you pick, and notifications go only to the targets you choose.
Home Assistant downloads a blueprint from GitHub when you import or re-import it. There is no telemetry anywhere in
this repository, and its CI switches off the GitHub CLI's opt-out telemetry. Details are in
[Privacy](docs/Privacy.md); report a vulnerability as described in [SECURITY.md](SECURITY.md).

## Contributing

Bug reports and pull requests are welcome: [open an issue](https://github.com/soullink9/HA-Marketplace-Blueprints/issues/new/choose).
How the repository is laid out and checked is in [Development](docs/Development.md) and
[CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

The blueprints use no outside data sources or services. They work with devices through
[Home Assistant](https://www.home-assistant.io/), [Zigbee2MQTT](https://www.zigbee2mqtt.io/) and the Yardian Local
integration, which you install separately under their own licences. This project is not affiliated with or endorsed by
Home Assistant, the Open Home Foundation, Nabu Casa, Zigbee2MQTT or Yardian.

The icon and the blueprint icons are original artwork made for this project.

Everything else was written for this project, with help from Claude, Anthropic's AI model.

## License

[MIT License](LICENSE). You may use, copy, change and share these blueprints freely, as long as you keep the
copyright notice.
