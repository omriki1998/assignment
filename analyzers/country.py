import geoip2.database
import geoip2.errors
from analyzers.base import BaseAnalyzer
from log_entry import LogEntry


class CountryAnalyzer(BaseAnalyzer):
    def __init__(self, db_path: str):
        super().__init__()
        self._reader = geoip2.database.Reader(db_path)

    @property
    def name(self) -> str:
        return "Country"

    def process(self, entry: LogEntry) -> None:
        try:
            response = self._reader.country(entry.ip)
            country = response.country.name or "Unknown"
        except (geoip2.errors.AddressNotFoundError, ValueError):
            country = "Unknown"
        self._counts[country] += 1

    def close(self):
        self._reader.close()
