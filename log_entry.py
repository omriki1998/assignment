from dataclasses import dataclass


@dataclass
class LogEntry:
    ip: str
    user_agent: str
    method: str
    status: str
    path: str
    timestamp: str
    bytes_sent: str
    referer: str
