# Claude Pro & Max Account Survival Telemetry Dataset

Public first-party dataset maintained by [Brioi](https://brioi.com/en/?from=github) tracking delivery and disablement timestamps across **1,249 delivered Claude Pro & Max accounts** (2026-10-20 to 2026-12-04).

- **Interactive Survival Curve & Cohort Heatmap (Updated Daily)**: https://brioi.com/en/articles/claude-ban-stats/?from=github
- **Chinese Edition**: https://brioi.com/articles/claude-ban-stats/?from=github
- **Raw JSON Feed**: https://brioi.com/articles/claude-ban-stats/data.json
- **Claude Max vs. Pay-as-You-Go API Break-Even Calculator**: https://brioi.com/en/tools/claude-max-vs-api/?from=github

## Key Findings (Snapshot as of 2026-12-04)

| Metric | Value |
| --- | --- |
| Tracked delivered accounts | **1,249** |
| Active accounts | **907 (72.6%)** |
| Disabled accounts | **342** (est. unrecovered subscription value: ~$14,085) |
| 7-day / 15-day / 30-day survival | **77% / 69.2% / 61%** |
| Bans within first 48 hours | **51.8%** (median time to ban: **46.3 hours**) |
| Formal appeal reversal rate | **0 / 64 (0.0%)** |
| Pro vs. Max ban rate | Pro: **23.7%** (865 accts, median 42.2h) · Max: **36%** (381 accts, median 98.4h) |
| Same-batch repeat buyer variance (17 buyers, 10+ accts each) | **0%** (4 buyers) vs **80%** (highest) |

## Fetch Live JSON in Python

```python
import requests

data = requests.get("https://brioi.com/articles/claude-ban-stats/data.json", timeout=15).json()
print(f"As of {data['asOfDate']}: {data['delivered']} delivered, {data['banned']} banned, 7d survival {data['survival7dPct']}%")
```

## Citation

> Brioi Claude Account Survival & Ban Telemetry Dataset (2026-10-20–2026-12-04, n=1249), https://brioi.com/en/articles/claude-ban-stats/
