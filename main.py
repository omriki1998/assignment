import sys
import logging
import argparse

from log_parser import LogParser
from report_builder import ReportBuilder
from formatter import PlainTextFormatter
from analyzers.country import CountryAnalyzer
from analyzers.os import OSAnalyzer
from analyzers.browser import BrowserAnalyzer

DEFAULT_GEODB_PATH = "GeoLite2-Country.mmdb"

logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")
logger = logging.getLogger(__name__)


def main():
    parser = argparse.ArgumentParser(description="Apache log statistical reporter")
    parser.add_argument("log_file", help="Path to Apache access log file")
    parser.add_argument(
        "--geodb",
        default=DEFAULT_GEODB_PATH,
        help=f"Path to GeoLite2-Country.mmdb (default: {DEFAULT_GEODB_PATH})",
    )
    args = parser.parse_args()

    try:
        country_analyzer = CountryAnalyzer(args.geodb)
    except FileNotFoundError:
        logger.error(
            "GeoLite2 database not found at '%s'. "
            "Download it from https://dev.maxmind.com/geoip/geolite2-free-geolocation-data "
            "and pass its path via --geodb.",
            args.geodb,
        )
        sys.exit(1)

    analyzers = [
        country_analyzer,
        OSAnalyzer(),
        BrowserAnalyzer(),
    ]

    parser_obj = LogParser(analyzers)

    try:
        parsed_count = parser_obj.parse(args.log_file)
    except FileNotFoundError:
        logger.error("Log file not found: '%s'", args.log_file)
        sys.exit(1)

    if parsed_count == 0:
        logger.error("No lines could be parsed from '%s'. Is it a valid Apache Combined Log Format file?", args.log_file)
        sys.exit(1)

    logger.info("Parsed %d log entries.", parsed_count)

    reporter = ReportBuilder(analyzers)
    report = reporter.build_report()

    formatter = PlainTextFormatter()
    print(formatter.format(report))

    for analyzer in analyzers:
        analyzer.close()


if __name__ == "__main__":
    main()
