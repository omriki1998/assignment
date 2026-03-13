from ua_parser import user_agent_parser
from analyzers.base import BaseAnalyzer
from log_entry import LogEntry


class OSAnalyzer(BaseAnalyzer):
    @property
    def name(self) -> str:
        return "OS"

    def process(self, entry: LogEntry) -> None:
        parsed = user_agent_parser.Parse(entry.user_agent)
        os_family = parsed.get("os", {}).get("family", "Unknown") or "Unknown"
        if os_family == "Other":
            os_family = "Unknown"
        self._counts[os_family] += 1
