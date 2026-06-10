import logging

from prepchess.settings import Settings

config = Settings()

formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
handler = logging.StreamHandler()
handler.setFormatter(formatter)

logger = logging.getLogger("app")
logger.setLevel(config.backend_log_level)
logger.addHandler(handler)
logger.propagate = False

__all__ = ["config"]
