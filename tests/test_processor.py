from pathlib import Path

from src.processor import process_csv


def test_process_csv_aggregation():
    sample_file = Path(
        "tests/sample.csv"
    )

    campaigns = process_csv(
        sample_file
    )

    assert len(campaigns) > 0
    assert "CMP029" in campaigns

    cmp029 = campaigns[
        "CMP029"
    ]

    # check calculate data 
    assert (
        cmp029[
            "total_impressions"
        ]
        == 70606
    )

    assert (
        cmp029[
            "total_clicks"
        ]
        == 2468
    )

    assert (
        round(
            cmp029[
                "total_spend"
            ],
            2,
        )
        == 2244.07
    )

    assert (
        cmp029[
            "total_conversions"
        ]
        == 112
    )

    assert (
        cmp029[
            "total_clicks"
        ]
        <= cmp029[
            "total_impressions"
        ]
    )

    assert (
        cmp029[
            "total_conversions"
        ]
        <= cmp029[
            "total_clicks"
        ]
    )