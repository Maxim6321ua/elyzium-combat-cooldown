# Кулдаун бою — Elyzium

[English](README.md) · **Українська**

Кулдаун телепортації після удару: телепорт відбудеться, коли бій закінчиться.

## Можливості
- Таймер над хотбаром
- API для інших плагінів (remaining(), черга)

## Встановлення
1. Відкрийте **Releases** праворуч і завантажте **`endstone_combat_cooldown-1.0.0-py3-none-any.whl`** з останнього релізу.
2. Скопіюйте файл `.whl` у папку `plugins/` вашого сервера [Endstone](https://github.com/EndstoneMC/endstone).
3. Перезапустіть сервер. У консолі має з’явитися `Enabling combat_cooldown`.

**Вимоги:** Endstone 0.11 або новіший, Bedrock Dedicated Server 1.26.60+, Python 3.10+.

### Інші плагіни Elyzium
- Інші плагіни не потрібні.

## Команди
У плагіна немає команд.

## Дозволи
| Дозвіл | Що дає | За замовчуванням |
|---|---|---|
| `combat_cooldown.bypass` | Без кулдауну телепортації після удару | ніхто (видати окремо) |

Дозволи видаються будь-яким плагіном дозволів (на Elyzium — [elyzium-ranks](https://github.com/Maxim6321ua/elyzium-ranks), `/rank`).

## Налаштування
Стандартний конфіг — `src/endstone_combat_cooldown/config.toml`; під час першого запуску він копіюється в `plugins/combat_cooldown/config.toml` у папці сервера (правити там, потім перезапуск). Розділи/опції верхнього рівня: `cooldown_seconds`, `tag_attacker`, `include_mobs`, `show_timer`, `messages`.

## Мови
Усі тексти — ключі `ely.*`: гравець з українською мовою гри бачить українську, решта — англійську. Серверні тексти беруться з `lang.json`, вшитого у wheel. Форми й перекладні повідомлення чату перекладає клієнт, тож встановіть пак ресурсів **Elyzium Texts** з [elyzium-i18n](https://github.com/Maxim6321ua/elyzium-i18n) (без нього гравці бачитимуть сирі ключі на кшталт `ely.arena.title`).

## Збірка з вихідників
```bash
pip install build
python -m build --wheel   # wheel з’явиться в dist/
```

---

## 💬 Спільнота

Бета-збірки, баг-репорти та голосування за нові функції:

[![Discord](https://discord.com/api/guilds/1461404933600444530/widget.png?style=banner2)](https://discord.gg/xTBa3JYG8n) [![Telegram](https://timoxacraft.com/live/telegram.png)](https://t.me/addonsmaxim)

[![YouTube](https://timoxacraft.com/live/youtube.png)](https://www.youtube.com/@TimoxaCraftStudio) [![TikTok](https://timoxacraft.com/live/tiktok.png)](https://www.tiktok.com/@timoxacraftstudio)

[![Website](https://timoxacraft.com/live/site.png)](https://timoxacraft.com)

Знайшли баг або маєте ідею? Напишіть нам — оновлення виходять завдяки вашим відгукам.

Створено **Timoxa Craft Studio (TCS)** · частина набору плагінів Elyzium Network.
