import math
import time
from collections.abc import Callable

from endstone import Player
from endstone.event import (
    ActorDamageEvent,
    EventPriority,
    PlayerDeathEvent,
    PlayerQuitEvent,
    event_handler,
)
from endstone.level import Location
from .i18n import lang_of, text
from endstone.plugin import Plugin

__all__ = ["CombatCooldownPlugin"]

BYPASS_PERMISSION = "combat_cooldown.bypass"

DEFAULT_MESSAGES = {
    "prefix": "§8[§cБій§8]§r ",
    "tagged": "§cВи в бою! Телепорт недоступний §f{seconds} с§c.",
    "queued": "§eВи в бою. Телепорт відбудеться через §f{seconds} с§e.",
    "left": "§aВи вийшли з бою.",
    "timer": "§cБій: §f{seconds} с",
    "timer_queued": "§cБій: §f{seconds} с §8| §eтелепорт очікує",
}


def _player_id(player: Player) -> str:
    return player.xuid or str(player.unique_id)


class CombatCooldownPlugin(Plugin):
    prefix = "CombatCooldown"
    api_version = "0.11"

    permissions = {
        "combat_cooldown.bypass": {
            "description": "Без кулдауну телепортації після удару",
            "default": False,
        },
    }

    def on_enable(self) -> None:
        self.save_default_config()
        config = self.config
        self.cooldown = max(1, int(config.get("cooldown_seconds", 30)))
        self.tag_attacker = bool(config.get("tag_attacker", True))
        self.include_mobs = bool(config.get("include_mobs", False))
        self.show_timer = bool(config.get("show_timer", True))
        self._messages = dict(DEFAULT_MESSAGES)
        self._messages.update({k: str(v) for k, v in dict(config.get("messages") or {}).items()})

        self._until: dict[str, float] = {}
        self._pending: dict[str, tuple[Location, Callable[[Player], None] | None]] = {}

        self.register_events(self)
        self.server.scheduler.run_task(self, self._tick, delay=20, period=20)

    def on_disable(self) -> None:
        self.server.scheduler.cancel_tasks(self)

    def _text(self, key: str, player=None, **kwargs) -> str:
        """Ukrainian from config.toml [messages]; other languages ely.combat.<key> ({seconds} stays a placeholder)."""
        template = self._messages.get(key, key)
        lang = lang_of(player)
        if lang != "uk":
            value = text(lang, f"ely.combat.{key}")
            if value != f"ely.combat.{key}":
                template = value
        return template.format(**kwargs)

    def _send(self, player: Player, key: str, **kwargs) -> None:
        player.send_message(self._text("prefix", player) + self._text(key, player, **kwargs))

    # ---- public API used by other plugins ----

    def remaining(self, player: Player) -> int:
        until = self._until.get(_player_id(player))
        return max(0, math.ceil(until - time.monotonic())) if until else 0

    def is_in_combat(self, player: Player) -> bool:
        return self.remaining(player) > 0

    def request_teleport(
        self, player: Player, location: Location, on_arrive: Callable[[Player], None] | None = None
    ) -> bool:
        """Teleports now, or queues the teleport until combat ends. Returns True if it happened immediately."""
        pid = _player_id(player)
        seconds = self.remaining(player)
        if seconds <= 0:
            self._pending.pop(pid, None)
            self._teleport(player, location, on_arrive)
            return True
        self._pending[pid] = (location, on_arrive)
        self._send(player, "queued", seconds=seconds)
        return False

    # ---- internals ----

    def _teleport(self, player: Player, location: Location, on_arrive) -> None:
        player.teleport(location)
        if on_arrive is not None:
            on_arrive(player)

    def tag(self, player: Player) -> None:
        if player.has_permission(BYPASS_PERMISSION):
            return
        was_in_combat = self.is_in_combat(player)
        self._until[_player_id(player)] = time.monotonic() + self.cooldown
        if not was_in_combat:
            self._send(player, "tagged", seconds=self.cooldown)

    def _tick(self) -> None:
        if not self._until:
            return
        online = {_player_id(p): p for p in self.server.online_players}
        now = time.monotonic()
        for pid, until in list(self._until.items()):
            player = online.get(pid)
            if player is None:
                self._until.pop(pid, None)
                self._pending.pop(pid, None)
                continue
            seconds = math.ceil(until - now)
            if seconds > 0:
                if self.show_timer:
                    key = "timer_queued" if pid in self._pending else "timer"
                    player.send_tip(self._text(key, player, seconds=seconds))
                continue
            self._until.pop(pid, None)
            self._send(player, "left")
            pending = self._pending.pop(pid, None)
            if pending is not None:
                self._teleport(player, *pending)

    @event_handler(priority=EventPriority.MONITOR, ignore_cancelled=True)
    def on_damage(self, event: ActorDamageEvent) -> None:
        victim = event.actor
        if not isinstance(victim, Player):
            return
        try:
            attacker = event.damage_source.actor
        except RuntimeError:
            attacker = None
        if isinstance(attacker, Player):
            if attacker.unique_id == victim.unique_id:
                return
            self.tag(victim)
            if self.tag_attacker:
                self.tag(attacker)
        elif attacker is not None and self.include_mobs:
            self.tag(victim)

    @event_handler
    def on_death(self, event: PlayerDeathEvent) -> None:
        pid = _player_id(event.player)
        self._until.pop(pid, None)
        self._pending.pop(pid, None)

    @event_handler
    def on_quit(self, event: PlayerQuitEvent) -> None:
        pid = _player_id(event.player)
        self._until.pop(pid, None)
        self._pending.pop(pid, None)
