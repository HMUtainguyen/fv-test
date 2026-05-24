from pathlib import Path

from src.processor import (
    process_csv,
)

from src.metrics import (
    calculate_metrics,
    get_top_ctr,
    get_top_cpa,
)


def test_ctr_and_cpa_formula():
    sample_file = Path(
        "tests/sample.csv"
    )

    campaigns = process_csv(
        sample_file
    )

    results = (
        calculate_metrics(
            campaigns
        )
    )

    cmp029 = next(
        campaign
        for campaign in results
        if campaign[
            "campaign_id"
        ]
        == "CMP029"
    )

    assert (
        round(
            cmp029["CTR"],
            4,
        )
        == 0.0350
    )

    assert (
        round(
            cmp029["CPA"],
            2,
        )
        == 20.04
    )

    expected_ctr = (
        cmp029[
            "total_clicks"
        ]
        /
        cmp029[
            "total_impressions"
        ]
    )

    expected_cpa = (
        cmp029[
            "total_spend"
        ]
        /
        cmp029[
            "total_conversions"
        ]
    )

    assert abs(
        cmp029["CTR"]
        - expected_ctr
    ) < 1e-6

    assert abs(
        cmp029["CPA"]
        - expected_cpa
    ) < 1e-6


def test_top_ctr():
    sample_file = Path(
        "tests/sample.csv"
    )

    campaigns = process_csv(
        sample_file
    )

    metrics = (
        calculate_metrics(
            campaigns
        )
    )

    top_ctr = get_top_ctr(
        metrics
    )

    assert (
        top_ctr[0][
            "campaign_id"
        ]
        == "CMP019"
    )

    assert (
        round(
            top_ctr[0]["CTR"],
            4,
        )
        == 0.0576
    )

    ctr_values = [
        campaign["CTR"]
        for campaign in top_ctr
    ]

    assert ctr_values == sorted(
        ctr_values,
        reverse=True,
    )

    assert len(
        top_ctr
    ) <= 10


def test_top_cpa():
    sample_file = Path(
        "tests/sample.csv"
    )

    campaigns = process_csv(
        sample_file
    )

    metrics = (
        calculate_metrics(
            campaigns
        )
    )

    top_cpa = get_top_cpa(
        metrics
    )

    assert (
        top_cpa[0][
            "campaign_id"
        ]
        == "CMP019"
    )

    assert (
        round(
            top_cpa[0]["CPA"],
            2,
        )
        == 7.33
    )

    cpa_values = [
        campaign["CPA"]
        for campaign in top_cpa
    ]

    assert all(
        cpa is not None
        for cpa in cpa_values
    )

    assert cpa_values == sorted(
        cpa_values
    )

    assert len(
        top_cpa
    ) <= 10