# Apache Log Statistical Reporter

## Quick Start

Install dependencies:
```bash
pip install -r requirements.txt
```

Run with the defaults included in this repo:
```bash
python main.py apache_log.txt
```

Or specify a custom GeoLite2 database path:
```bash
python main.py apache_log.txt --geodb /path/to/GeoLite2-Country.mmdb
```

---

## High Level Design

| Component | Responsibility |
|---|---|
| **main** | Orchestrator — initializes and wires all components together |
| **LogParser** | Reads the log file, iterates over all lines, and parses each into a `LogEntry` using regex |
| **LogEntry** | Data object that transfers a parsed log line from `LogParser` to the analyzers |
| **Analyzer** | Handles data analysis for a single dimension. Each analyzer is initialized once and keeps its results in memory |
| **ReportBuilder** | Aggregates results from all analyzers into a single object, ready for formatting |
| **Formatter** | Abstract interface — each implementation must implement `format()`. Currently `PlainTextFormatter` is provided |

---

## Key Abstractions

### Analyzer
All components work directly with the `Analyzer` interface. Each analyzer must implement:
- `name` — how the dimension will be labeled in the report
- `process(entry)` — receives the full `LogEntry` and updates internal state
- `close()` _(optional)_ — closes any resources held by the analyzer (e.g. a database connection)

### Formatter
Each formatter must implement `format(data: list[dict])`, where the input is the output of `ReportBuilder`. The `main` decides which formatter to use.

---

## Extensibility

**Adding a new dimension (analyzer)**
1. Create a new class in `analyzers/` that extends `BaseAnalyzer`
2. Implement `name` and `process()` — the analyzer receives the full `LogEntry` and decides what to extract
3. Add it to the analyzers list in `main.py`

**Adding a new output format**
1. Create a new class that implements the `Formatter` interface
2. Implement `format(data: list[dict])` — the input is the structured output of `ReportBuilder`
3. Swap it in at the `main.py` call site

---

## Technology Choices

| Choice | Rationale |
|---|---|
| **Python** | Fast development, rich ecosystem for parsing and data tasks, readable code that demonstrates design patterns clearly |
| **ua_parser** | Long-standing library, reliable and widely recommended for user-agent parsing |

---

## Trade-offs & Assumptions

The parsing loop is single-threaded — each `LogEntry` is fed to all analyzers sequentially. If `process()` were expensive, this becomes a bottleneck.

Python's GIL makes this worse: even with threads, only one thread executes Python bytecode at a time, so true parallelism requires multiprocessing, which adds overhead. A language without a GIL (Go, Java, Rust) could run analyzers concurrently on each entry with real threads.
