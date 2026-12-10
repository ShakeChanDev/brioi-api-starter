# Claude Pro & Max Account Survival Telemetry Dataset

Public first-party dataset maintained by [Brioi](https://brioi.com/en/?from=github) tracking delivery and disablement timestamps across **1,706 delivered Claude Pro & Max accounts** (2026-10-20 to 2026-12-10, updated daily).

- **Interactive Survival Curve & Cohort Heatmap (Updated Daily)**: https://brioi.com/en/articles/claude-ban-stats/?from=github
- **Chinese Edition**: https://brioi.com/articles/claude-ban-stats/?from=github
- **Raw JSON Feed**: https://brioi.com/articles/claude-ban-stats/data.json
- **Claude Max vs. Pay-as-You-Go API Break-Even Calculator**: https://brioi.com/en/tools/claude-max-vs-api/?from=github

## Key Findings (Snapshot as of 2026-12-10)

| Metric | Value |
| --- | --- |
| Tracked delivered accounts | **1,706** |
| Active accounts | **1,128 (66.1%)** |
| Disabled accounts | **578** (est. unrecovered subscription value across 569 priced accounts: **~$20,262**) |
| 7-day / 15-day / 30-day survival | **74.5% / 67.0% / 53.4%** |
| Bans within first 48 hours | **48.1%** (median time to ban: **53.4 hours**) |
| Formal appeal reversal rate | **0 / 64 (0.0%)** |
| Single-day enforcement peak | **93 accounts disabled** on 2026-11-13 |
| Same-batch repeat buyer variance (10+ accounts each) | **0%** (zero bans) vs **90%** (highest) — environment & network hygiene dominate |

## Fetch Live JSON in Python

```python
import requests

data = requests.get("https://brioi.com/articles/claude-ban-stats/data.json", timeout=15).json()
print(
    f"As of {data['asOfDate']}: {data['delivered']} delivered, {data['banned']} banned, "
    f"7d survival {data['survival7dPct']}%, 48h share {data['bannedWithin48hPct']}%"
)
```

## Citation

> Brioi Claude Account Survival & Ban Telemetry Dataset (2026-10-20–2026-12-10, n=1706), https://brioi.com/en/articles/claude-ban-stats/
