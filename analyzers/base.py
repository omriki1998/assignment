from abc import ABC, abstractmethod
from collections import defaultdict
from log_entry import LogEntry


class BaseAnalyzer(ABC):
    def __init__(self):
        self._counts: dict[str, int] = defaultdict(int)

    @property
    @abstractmethod
    def name(self) -> str:
        pass

    @abstractmethod
    def process(self, entry: LogEntry) -> None:
        pass

    def get_results(self) -> dict[str, int]:
        return dict(self._counts)

    def close(self) -> None:
        pass
