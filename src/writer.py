import csv
from pathlib import Path


HEADERS = [
    "campaign_id",
    "total_impressions",
    "total_clicks",
    "total_spend",
    "total_conversions",
    "CTR",
    "CPA",
]


def write_csv(
    file_path: Path,
    rows
):
    with open(
        file_path,
        mode="w",
        newline="",
        encoding="utf-8",
    ) as csv_file:

        writer = csv.writer(
            csv_file
        )

        writer.writerow(
            HEADERS
        )

        for row in rows:
            writer.writerow(
                [
                    row[
                        "campaign_id"
                    ],
                    row[
                        "total_impressions"
                    ],
                    row[
                        "total_clicks"
                    ],
                    f'{row["total_spend"]:.2f}',
                    row[
                        "total_conversions"
                    ],
                    f'{row["CTR"]:.4f}',
                    (
                        f'{row["CPA"]:.2f}'
                        if row["CPA"]
                        is not None
                        else ""
                    ),
                ]
            )