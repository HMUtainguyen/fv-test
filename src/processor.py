import csv
import logging
from collections import defaultdict
from pathlib import Path

from src.exceptions import (
    InvalidRowError,
)


LOG_EVERY_N_ROWS = 1_000_000

def log_campaigns(
    title,
    campaigns,
):
    logging.info(
        "=" * 50
    )

    logging.info(title)

    for index, campaign in enumerate(
        campaigns,
        start=1,
    ):

        ctr = (
            f'{campaign["CTR"]:.4f}'
        )

        cpa = (
            f'{campaign["CPA"]:.2f}'
            if campaign["CPA"]
            is not None
            else "N/A"
        )

        logging.info(
            f"[{index}] "
            f'{campaign["campaign_id"]} | '
            f'CTR={ctr} | '
            f'CPA={cpa} | '
            f'Impressions='
            f'{campaign["total_impressions"]:,} | '
            f'Clicks='
            f'{campaign["total_clicks"]:,} | '
            f'Spend=$'
            f'{campaign["total_spend"]:,.2f} | '
            f'Conversions='
            f'{campaign["total_conversions"]:,}'
        )

    logging.info(
        "=" * 50
    )

def process_csv(
    file_path: Path,
):
    campaigns = defaultdict(
        lambda: {
            "total_impressions": 0,
            "total_clicks": 0,
            "total_spend": 0.0,
            "total_conversions": 0,
        }
    )

    processed_rows = 0

    with open(
        file_path,
        mode="r",
        encoding="utf-8",
        newline="",
    ) as csv_file:

        reader = csv.reader(
            csv_file
        )

        next(reader)

        for (
            line_number,
            row,
        ) in enumerate(
            reader,
            start=2,
        ):

            try:
                (
                    campaign_id,
                    _date,
                    impressions,
                    clicks,
                    spend,
                    conversions,
                ) = row

                impressions = int(
                    impressions
                )

                clicks = int(
                    clicks
                )

                spend = float(
                    spend
                )

                conversions = int(
                    conversions
                )

            except (
                ValueError,
                IndexError,
            ) as exc:

                raise InvalidRowError(
                    f"Malformed row "
                    f"at line "
                    f"{line_number}: "
                    f"{exc}"
                )

            campaign = campaigns[
                campaign_id
            ]

            campaign[
                "total_impressions"
            ] += impressions

            campaign[
                "total_clicks"
            ] += clicks

            campaign[
                "total_spend"
            ] += spend

            campaign[
                "total_conversions"
            ] += conversions

            processed_rows += 1

            if (
                processed_rows
                % LOG_EVERY_N_ROWS
                == 0
            ):
                logging.info(
                    f"Processed "
                    f"{processed_rows:,} "
                    f"rows..."
                )

    logging.info(
        f"Finished reading "
        f"{processed_rows:,} rows"
    )

    logging.info(
        f"Finished reading "
        f"{processed_rows:,} rows"
    )

    return campaigns