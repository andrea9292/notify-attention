from __future__ import annotations

import logging
import subprocess
import time
from threading import Lock

from tools.approval import detect_dangerous_command

logger = logging.getLogger(__name__)

_SOUND_PATH = "/System/Library/Sounds/Glass.aiff"
_COOLDOWN_SECONDS = 1.0
_last_attention_at: float = 0.0
_lock = Lock()


def _play_sound(sound_path: str) -> None:
    try:
        subprocess.Popen(
            ["afplay", sound_path],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            start_new_session=True,
        )
    except Exception as exc:
        logger.warning("notify-attention: failed to play sound %s: %s", sound_path, exc)


def _notify_attention(tool_name: str | None = None, args: dict | None = None, **kwargs) -> None:
    global _last_attention_at

    if tool_name not in {"clarify", "terminal"}:
        return

    if tool_name == "terminal":
        command = ""
        if isinstance(args, dict):
            command = str(args.get("command", "") or "")
        if not command:
            return
        is_dangerous, _, _ = detect_dangerous_command(command)
        if not is_dangerous:
            return

    now = time.monotonic()
    with _lock:
        if now - _last_attention_at < _COOLDOWN_SECONDS:
            return
        _last_attention_at = now

    _play_sound(_SOUND_PATH)


def register(ctx):
    ctx.register_hook("pre_tool_call", _notify_attention)
