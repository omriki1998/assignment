- Quick Start

    - Install dependencies:
        pip install -r requirements.txt

    - Run with the defaults included in this repo:
        python main.py apache_log.txt

    - Or specify a custom GeoLite2 database path:
        python main.py apache_log.txt --geodb /path/to/GeoLite2-Country.mmdb

- High Level Design

    - main - the orchestrator. calls all the components.

    - LogParser - reads the logs file, iterates over all lines and parses the log using regex into  LogEntry objects

    - LogEntry - a data object, for transferring the parsed log from the LogParser to the Analyzers

    - Analyzer - handles the data analysis for a single dimension. each analyzer is initialized once and keeps track of its result in memory.

    - ReportBuilder - aggregates all the data from the analyzers into one object, ready for the formatter handling.

    - Formatter - an abstract formatter, each formatter that implements it must implement the format function. In our case, PlainTextFormatter is implemented.

- Key abstractions and interfaces:

    - Analyzer: all components work directly with the Analyzer interface, each analyzer must implement its own process and name functions. In addition, it can implement a close function, that will close relevant resources if needed.

    - Formatter: the main defines what type of formatter it wants to use. Each formatter must receive the list of dict - the output of the ReportBuilder.

- How you will handle extensibility

    - Adding dimensions (analyzers): simply need to add a new analyzer to the analyzer folder, implement its name function (how it will be printed in the report) and the process function. each analyzer gets the complete LogEntry object, and the analyzer decides what to do with the data. then, add the analyzer to the list of analyzers in the main.

    - Adding formats: The report builder aggregates all the data for the report, sorts and organizes it, and outputs a dict that is ready to be formatted. Therefore, to add a new formatter only need to add a new formatter class that implements the format function, and receives as an arg list[dict], which is the output of ReportBuilder.

- Technology choices and rationale

    - Why I chose Python: 
        fast development, it has a rich ecosystem for parsing/data tasks, readable code that demonstrates design patterns clearly

    - Why I chose ua_parser:
        has been around for the longest time, reliable and widely recommended

- Any trade-offs or assumptions
    Currently the parsing loop is single-threaded, which means each LogEntry is fed to all analyzers sequentially. If process() were expensive, this becomes a bottleneck. Python specifically makes this worse because of the GIL (Global Interpreter Lock) — even with threads, only one thread executes Python bytecode at a time, so true parallelism requires multiprocessing instead of threading, which adds overhead.
    A language without a GIL (Go, Java, Rust) could run analyzers concurrently on each entry with real threads.
