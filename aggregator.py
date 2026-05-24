import time
import psutil
import os
import argparse
import logging
import time
from pathlib import Path

from src.processor import process_csv
from src.metrics import (
    calculate_metrics,
    get_top_ctr,
    get_top_cpa,
)
from src.writer import write_csv
from src.exceptions import AggregationError

logging.basicConfig(
    level=logging.INFO,
    format=("%(asctime)s | " "%(levelname)s | " "%(message)s"),
)
process = psutil.Process(os.getpid())


def parse_args():
    parser = argparse.ArgumentParser(description="Ad Performance Aggregator")

    parser.add_argument(
        "--input",
        required=True,
        help="Path to input CSV file",
    )

    parser.add_argument(
        "--output",
        required=True,
        help="Output directory",
    )

    return parser.parse_args()


def main():
    total_start = time.perf_counter()

    args = parse_args()

    input_path = Path(args.input)
    output_dir = Path(args.output)

    if not input_path.exists():
        raise FileNotFoundError(f"Input file not found: " f"{input_path}")

    output_dir.mkdir(
        parents=True,
        exist_ok=True,
    )

    file_size_mb = input_path.stat().st_size / (1024 * 1024)

    logging.info(f"Input file: {input_path}")

    logging.info(f"File size: " f"{file_size_mb:.2f} MB")

    try:
        # -------------------
        # CSV Processing
        # -------------------
        processing_start = time.perf_counter()

        logging.info("Processing CSV...")

        aggregated = process_csv(input_path)

        processing_time = time.perf_counter() - processing_start

        logging.info("CSV processing completed " f"in {processing_time:.2f}s")

        logging.info(f"Campaigns found: " f"{len(aggregated):,}")

        # -------------------
        # Metrics
        # -------------------
        metrics_start = time.perf_counter()

        logging.info("Calculating metrics...")

        campaigns = calculate_metrics(aggregated)

        top_ctr = get_top_ctr(campaigns)

        top_cpa = get_top_cpa(campaigns)

        metrics_time = time.perf_counter() - metrics_start

        logging.info("Metrics calculated " f"in {metrics_time:.2f}s")

        # -------------------
        # Write CSV
        # -------------------
        write_start = time.perf_counter()

        ctr_output = output_dir / "top10_ctr.csv"

        cpa_output = output_dir / "top10_cpa.csv"

        write_csv(ctr_output, top_ctr)

        write_csv(cpa_output, top_cpa)

        write_time = time.perf_counter() - write_start

        logging.info("CSV files written " f"in {write_time:.2f}s")

        total_time = time.perf_counter() - total_start

        logging.info("=" * 50)

        logging.info("PROCESS COMPLETED")

        logging.info(f"CTR output: " f"{ctr_output}")

        logging.info(f"CPA output: " f"{cpa_output}")

        logging.info(f"Total execution " f"time: " f"{total_time:.2f}s")

        logging.info("=" * 50)
        peak_memory_mb = process.memory_info().rss / 1024 / 1024

        logging.info(f"Peak memory usage: " f"{peak_memory_mb:.2f} MB")

    except AggregationError as exc:
        logging.error(f"Aggregation error: " f"{exc}")

    except Exception as exc:
        logging.exception(f"Unexpected error: " f"{exc}")


if __name__ == "__main__":
    main()
