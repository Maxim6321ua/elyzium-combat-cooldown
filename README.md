# Combat Cooldown — Elyzium

**English** · [Українська](README.uk.md)

Teleport cooldown after taking a hit: the teleport waits until combat ends.

## Features
- Action-bar timer
- API for other plugins (remaining(), queue)

## Installation
1. Open **Releases** on the right and download **`endstone_combat_cooldown-1.0.0-py3-none-any.whl`** from the latest release.
2. Copy the `.whl` file into the `plugins/` folder of your [Endstone](https://github.com/EndstoneMC/endstone) server.
3. Restart the server. In the console you should see `Enabling combat_cooldown`.

**Requirements:** Endstone 0.11 or newer, Bedrock Dedicated Server 1.26.60+, Python 3.10+.

### Other Elyzium plugins
- No other plugins needed.

## Commands
This plugin has no commands.

## Permissions
| Permission | Gives | Default |
|---|---|---|
| `combat_cooldown.bypass` | No teleport cooldown after a hit | nobody (grant it) |

Grant permissions with any permission plugin (on Elyzium: [elyzium-ranks](https://github.com/Maxim6321ua/elyzium-ranks), `/rank`).

## Configuration
The default config is `src/endstone_combat_cooldown/config.toml`; on first start it is copied to `plugins/combat_cooldown/config.toml` in the server folder (edit it there, then restart). Comments in the file are in Ukrainian. Top-level sections/options: `cooldown_seconds`, `tag_attacker`, `include_mobs`, `show_timer`, `messages`.

## Languages
Every text is a lang key `ely.*`: players whose game is in Ukrainian see Ukrainian, everyone else sees English. Server-side texts use the `lang.json` bundled in the wheel. Forms and translatable chat messages are translated by the client, so install the **Elyzium Texts** resource pack from [elyzium-i18n](https://github.com/Maxim6321ua/elyzium-i18n) (without it players see raw keys like `ely.arena.title`).

## Building from source
```bash
pip install build
python -m build --wheel   # the wheel appears in dist/
```

---
Private repository of Timoxa Craft Studio (TCS). Part of the Elyzium Network plugin set.
