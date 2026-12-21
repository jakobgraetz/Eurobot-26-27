import time
from typing import Literal

class Logger:
    log_level = Literal["INFO", "WARN", "ERROR"]

    def __init__(self) -> None:
        print(self._now())
        pass

    def _now(self) -> str:
        return str(time.localtime())
