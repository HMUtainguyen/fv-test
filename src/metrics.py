def calculate_metrics(
    aggregated_data
):
    results = []

    for (
        campaign_id,
        data,
    ) in aggregated_data.items():

        impressions = data[
            "total_impressions"
        ]

        clicks = data[
            "total_clicks"
        ]

        spend = data[
            "total_spend"
        ]

        conversions = data[
            "total_conversions"
        ]

        ctr = (
            clicks / impressions
            if impressions > 0
            else 0
        )

        cpa = (
            spend / conversions
            if conversions > 0
            else None
        )

        results.append(
            {
                "campaign_id": campaign_id,
                "total_impressions":
                    impressions,
                "total_clicks":
                    clicks,
                "total_spend":
                    spend,
                "total_conversions":
                    conversions,
                "CTR": ctr,
                "CPA": cpa,
            }
        )

    return results


def get_top_ctr(
    campaigns,
    limit=10
):
    return sorted(
        campaigns,
        key=lambda x: x["CTR"],
        reverse=True,
    )[:limit]


def get_top_cpa(
    campaigns,
    limit=10
):
    filtered = [
        campaign
        for campaign in campaigns
        if campaign["CPA"]
        is not None
    ]

    return sorted(
        filtered,
        key=lambda x: x["CPA"]
    )[:limit]