# Claude Pro & Max Account Survival Telemetry Dataset

Public first-party dataset maintained by [Brioi](https://brioi.com/en/?from=github) tracking delivery and disablement timestamps across **2,066 delivered Claude Pro & Max accounts** (2026-10-20 to 2026-12-18, updated daily).

- **Interactive Survival Curve & Cohort Heatmap (Updated Daily)**: https://brioi.com/en/articles/claude-ban-stats/?from=github
- **Chinese Edition**: https://brioi.com/articles/claude-ban-stats/?from=github
- **Raw JSON Feed**: https://brioi.com/articles/claude-ban-stats/data.json
- **Claude Max vs. Pay-as-You-Go API Break-Even Calculator**: https://brioi.com/en/tools/claude-max-vs-api/?from=github

## Key Findings (Snapshot as of 2026-12-18)

| Metric | Value |
| --- | --- |
| Tracked delivered accounts | **2,066** |
| Active accounts | **1,188 (57.5%)** |
| Disabled accounts | **878** (est. unrecovered subscription value: **~$29,949**) |
| 7-day / 30-day survival | **72.7% / 48.2%** |
| Bans within first 48 hours | **38.3%** (median time to ban: **96.0 hours**) |
| Formal appeal reversal rate | **0 / 70 (0.0%)** |
| Same-batch repeat buyer variance (10+ accounts each, 27 buyers) | **0%** (2 zero-ban buyers) vs **90%** (highest) — environment & network hygiene dominate |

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

> Brioi Claude Account Survival & Ban Telemetry Dataset (2026-10-20–2026-12-18, n=2066), https://brioi.com/en/articles/claude-ban-stats/
