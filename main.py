import logging
import os
from pathlib import Path

from config import DATA_DIR
from storage import SettingsRepository, StatsRepository
from ui.main_window import MainWindow


def _ensure_data_dir() -> None:
    """Создать каталог для данных, если не существует."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def setup_logging() -> None:
    """Настроить базовое логирование."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )


def main() -> None:
    setup_logging()
    _ensure_data_dir()

    try:
        # Загрузка данных
        settings = SettingsRepository.load()
        stats = StatsRepository.load()

        # Создание и запуск приложения
        app = MainWindow(settings=settings, stats=stats)
        app.initialize()
        app.mainloop()

    except KeyboardInterrupt:
        logger = logging.getLogger(__name__)
        logger.info("Приложение остановлено пользователем")
    except Exception:
        logger = logging.getLogger(__name__)
        logger.exception("Критическая ошибка при запуске приложения")
        raise


if __name__ == "__main__":
    main()
