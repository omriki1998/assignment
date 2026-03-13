from abc import ABC, abstractmethod


class Formatter(ABC):
    @abstractmethod
    def format(self, report: list[dict]) -> str:
        pass


class PlainTextFormatter(Formatter):
    def format(self, report: list[dict]) -> str:
        lines = []
        for section in report:
            lines.append(f"{section['dimension']}:")
            if not section["entries"]:
                lines.append("  No data")
            else:
                for entry in section["entries"]:
                    lines.append(f"{entry['value']} {entry['percentage']:.2f}%")
            lines.append("")
        return "\n".join(lines).rstrip()
