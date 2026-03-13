from analyzers.base import BaseAnalyzer


class ReportBuilder:
    def __init__(self, analyzers: list[BaseAnalyzer]):
        self._analyzers = analyzers

    def build_report(self) -> list[dict]:
        report = []
        for analyzer in self._analyzers:
            counts = analyzer.get_results()
            total = sum(counts.values())
            if total == 0:
                report.append({"dimension": analyzer.name, "entries": []})
                continue
            entries = [
                {"value": value, "count": count, "percentage": count / total * 100}
                for value, count in counts.items()
            ]
            entries.sort(key=lambda e: e["count"], reverse=True)
            report.append({"dimension": analyzer.name, "entries": entries})
        return report
