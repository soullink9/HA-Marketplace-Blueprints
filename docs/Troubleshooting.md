# Troubleshooting

## Seeing what an automation did

Open the automation (**Settings → Automations & scenes**), then **⋮ → Traces**. A trace shows which trigger fired,
which conditions passed and every action that ran, with the values the blueprint worked out. It is the quickest way
to see why lights, a fan or the curtains did (or didn't) change.

## Debug logging

Adaptive Lights and Bathroom Fan have a **Debug logging** switch under **Advanced**. With it on, each run writes the
entity IDs, states and the decision it made to the Home Assistant log (**Settings → System → Logs**). Turn it off when
you're done, and check the log before sharing it, because it names your entities.

## Common questions

- **I re-imported, but nothing changed.** Re-import fetches from `main`; make sure the version in the blueprint's name
  went up. If it didn't, your copy may have no `source_url` (see
  [Installation](Installation.md#moving-an-existing-copy-over-to-github-updates)).
- **A setting I changed disappeared.** It belongs to a feature that is now off. Hidden settings go back to their
  defaults; turn the feature on again to see it.
- **Something happened right after a restart.** Sensors come back from "unknown" after a restart. The blueprints
  ignore those changes where it matters (Adaptive Lights, for example); if one doesn't, please report it.
- **Home Assistant refuses to import a blueprint.** Check that you run Home Assistant 2026.11 or newer.

## Reporting a bug

[Open an issue](https://github.com/soullink9/HA-Marketplace-Blueprints/issues/new/choose) with your Home Assistant
version, the blueprint and its version, what happened and what you expected, and the automation's trace or the log.
