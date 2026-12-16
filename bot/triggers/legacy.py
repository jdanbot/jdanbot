from pathlib import Path

from msgspec import toml

triggers = toml.decode(
    Path("bot/triggers/legacy_triggers.toml").read_text()
)
