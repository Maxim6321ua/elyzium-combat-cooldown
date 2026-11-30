# Combat Cooldown — Elyzium

Teleport cooldown after taking a hit: the teleport waits until combat ends.

> 🇺🇦 Кулдаун телепортації після удару: телепорт відбувається, коли бій закінчиться

Part of the **Elyzium Network** plugin set by Timoxa Craft Studio (Minecraft Bedrock, [Endstone](https://github.com/EndstoneMC/endstone)).

## Features
- Action-bar timer
- API for other plugins (remaining(), queue)

## Install
1. Download `endstone_combat_cooldown-1.0.0-py3-none-any.whl` from the latest **Release** of this repo.
2. Put the `.whl` file into the `plugins/` folder of your Endstone server.
3. Restart the server. The config appears in `plugins/combat_cooldown/config.toml` (the plugin data folder) on first start.

Requirements: Endstone 0.11+, Bedrock Dedicated Server 1.26.60+, Python 3.10+.

### Works with
- none

## Commands
- none

## Permissions
| Permission | Description | Default |
|---|---|---|
| `combat_cooldown.bypass` | Без кулдауну телепортації після удару | False |

## Languages
Texts are lang keys `ely.*`: Ukrainian for players whose game is in Ukrainian, English for everyone else. Server-side texts come from the bundled `lang.json`; forms and chat texts sent as translatable keys need the **Elyzium Texts** resource pack (repo `elyzium-i18n`, or the `elyzium-leaderboards-pack` RP).


## Build from source
```bash
pip install build
python -m build --wheel
```
The wheel is written to `dist/`.

---
Private repository of Timoxa Craft Studio. Version 1.0.0.
