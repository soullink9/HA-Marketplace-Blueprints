# Privacy

The blueprints run inside your own Home Assistant. They have no accounts, no API keys and no tracking, and they make
no requests of their own. Everything they do goes through the devices and notification targets you pick.

| Sent to | What is sent | Why | How often |
|---|---|---|---|
| `github.com` (by Home Assistant) | A normal download request for the blueprint file | Importing or updating the blueprint | Only when you press **Import blueprint** or **Re-import blueprint** |
| Notification targets you pick (Indoor Air, Lawn Watering) | The automation's message, for example "Watering stopped" | To tell you what happened | Only when the automation has something to report |
| Your own MQTT broker, for Zigbee2MQTT (Mood Lamp with zones) | Zone colors, an effect with its colors and speed, or a scene number for your lamps | Showing the mood on the lamp's zones | Once when a mood starts |
| Your Yardian controller, through the Yardian Local integration (Lawn Watering) | Start and stop commands for the zones | Watering | When a watering run starts or stops |

Your own actions (in Bathroom Fan and Zigbee2MQTT Button) can do anything you write in them; that is up to you.

## Telemetry

None. No blueprint, script, test or workflow in this repository sends analytics, usage reports or anything else
about you or your use. Tools that have telemetry are switched off in every workflow:

| Tool | What was checked and done |
|---|---|
| GitHub CLI (`gh`), used by GitHub's release workflow | Telemetry on by default; switched off with `GH_TELEMETRY=false` and `DO_NOT_TRACK=1` |
| `actions/checkout` on pull requests | Sends a report to GitHub with no off switch; workflows that run on pull requests fetch with plain `git` instead |
| `actions/setup-python`, ruff | Checked: no telemetry |
| pip installing ruff from PyPI | Its User-Agent (operating system, Python version) feeds PyPI's public download statistics. That is PyPI's server log, not code in this repository, and can't be switched off |

A test (`tests/test_release.py`) fails if a workflow is missing the switches above, and another
(`tests/test_blueprints.py`) fails if a blueprint contains any outside address other than this repository.

## Security

- **Credentials:** the blueprints store none. Devices and notification targets are picked from Home Assistant.
- **Your own actions** run with the same rights as any automation, so they can do anything Home Assistant can. Only
  paste actions you understand, and never ones from a source you don't trust.
- **Debug logging** (Adaptive Lights, Bathroom Fan and Mood Lamp) writes entity IDs and states to the log. Turn it off when you're
  done, and check the log before sharing it.
- **Updates** come from the `main` branch. To review each change before it reaches your home, import from a release
  tag instead (see [Installation](Installation.md#staying-on-a-fixed-version)).
- **Reporting a vulnerability:** see [SECURITY.md](../SECURITY.md). Please don't post it in a public issue.
