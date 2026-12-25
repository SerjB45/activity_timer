from pathlib import Path
import sys
import os


# Пути — данные сохраняются в APPDATA пользователя, а не рядом с .exe.
# Это нужно, потому что при --onefile PyInstaller распакуется во временную
# папку, которая удаляется после завершения работы.
def _data_dir() -> Path:
    if getattr(sys, "frozen", False):
        # Скомпилированное приложение
        base = Path(os.environ.get("APPDATA", Path.home()))
    else:
        # Скрипт в разработке
        base = Path(__file__).resolve().parent
    return base / "activity_timer"


DATA_DIR = _data_dir()
SETTINGS_FILE = DATA_DIR / "activity_settings.json"
STATS_FILE = DATA_DIR / "activity_stats.json"

# Значения по умолчанию
DEFAULT_WORK_MINUTES = 25
DEFAULT_REST_MINUTES = 5

# Границы настроек
MIN_WORK_MINUTES = 1
MAX_WORK_MINUTES = 240
MIN_REST_MINUTES = 1
MAX_REST_MINUTES = 120

# Параметры таймера
TICK_INTERVAL_MS = 150
STATS_REFRESH_INTERVAL_MS = 1_000
STATS_SAVE_INTERVAL_SECONDS = 30
MAX_PHASE_TRANSITIONS = 100

# Дни недели (русский)
DAY_NAMES_RU = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]

# Размеры окна
WINDOW_WIDTH = 900
WINDOW_HEIGHT = 700
WINDOW_MIN_WIDTH = 760
WINDOW_MIN_HEIGHT = 620

# Заголовок приложения
APP_TITLE = "\U0001f345 Таймер активности \u2014 Pomodoro"
