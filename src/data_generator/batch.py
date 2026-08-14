import argparse
import logging
from src.data_generator.generators import generate_dataset
from src.database.loaders import load_historical_dataset
from src.logging_config import configure_logging

logger = logging.getLogger(__name__)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate historical SwiftRoute delivery data.")
    parser.add_argument("--days", type=int, default=90)
    parser.add_argument("--deliveries-per-day", type=int, default=120)
    parser.add_argument("--load", action="store_true", help="Load generated data into PostgreSQL raw schema.")
    args = parser.parse_args()

    configure_logging()
    logger.info("batch_generation_started days=%s deliveries_per_day=%s", args.days, args.deliveries_per_day)
    dataset = generate_dataset(days=args.days, deliveries_per_day=args.deliveries_per_day)
    logger.info(
        "batch_generation_finished customers=%s drivers=%s deliveries=%s events=%s",
        len(dataset.customers),
        len(dataset.drivers),
        len(dataset.deliveries),
        len(dataset.events),
    )
    if args.load:
        load_historical_dataset(dataset)


if __name__ == "__main__":
    main()

