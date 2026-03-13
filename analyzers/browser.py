from ua_parser import user_agent_parser
from analyzers.base import BaseAnalyzer
from log_entry import LogEntry


class BrowserAnalyzer(BaseAnalyzer):
    @property
    def name(self) -> str:
        return "Browser"

    def process(self, entry: LogEntry) -> None:
        parsed = user_agent_parser.Parse(entry.user_agent)
        browser_family = parsed.get("user_agent", {}).get("family", "Unknown") or "Unknown"
        if browser_family == "Other":
            browser_family = "Unknown"
        self._counts[browser_family] += 1
