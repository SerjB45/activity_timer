"""Централизованная логика воспроизведения звука."""

from __future__ import annotations

import logging
import sys

logger = logging.getLogger(__name__)


def play_sound(root=None) -> None:
    """Воспроизвести звук уведомления.

    Args:
        root: Корневой виджет tkinter (используется как fallback).
    """
    try:
        if sys.platform == "win32":
            import winsound
            winsound.MessageBeep(winsound.MB_OK)
        elif root is not None:
            root.bell()
    except (OSError, RuntimeError, Exception) as exc:
        logger.warning("Не удалось воспроизвести звук: %s", exc, exc_info=True)
