import re
import logging
from log_entry import LogEntry
from analyzers.base import BaseAnalyzer

LOG_PATTERN = re.compile(
    r'(?P<ip>\S+)'           # IP
    r'\s+\S+'                # ident (-)
    r'\s+\S+'                # authuser (-)
    r'\s+\[(?P<timestamp>[^\]]+)\]'  # [timestamp]
    r'\s+"(?P<method>\S+)\s+(?P<path>\S+)\s+\S+"'  # "METHOD /path HTTP/x.x"
    r'\s+(?P<status>\d+)'   # status code
    r'\s+(?P<bytes>\S+)'    # bytes
    r'(?:\s+"(?P<referer>[^"]*)")?'   # "referer" (optional)
    r'(?:\s+"(?P<user_agent>[^"]*)")?'  # "user_agent" (optional)
)

logger = logging.getLogger(__name__)


class LogParser:
    def __init__(self, analyzers: list[BaseAnalyzer]):
        self._analyzers = analyzers

    def parse(self, filepath: str) -> int:
        parsed_count = 0
        with open(filepath, "r", errors="replace") as f:
            for lineno, line in enumerate(f, start=1):
                line = line.rstrip("\n")
                match = LOG_PATTERN.match(line)
                if not match:
                    logger.debug("Line %d did not match log pattern: %s", lineno, line[:100])
                    continue
                entry = LogEntry(
                    ip=match.group("ip"),
                    user_agent=match.group("user_agent") or "",
                    method=match.group("method"),
                    status=match.group("status"),
                    path=match.group("path"),
                    timestamp=match.group("timestamp"),
                    bytes_sent=match.group("bytes"),
                    referer=match.group("referer") or "",
                )
                for analyzer in self._analyzers:
                    analyzer.process(entry)
                parsed_count += 1
        return parsed_count
