# Data dictionary

All tables are deterministic synthetic data built by `scripts/build_workbench.py`; they include no real fan, customer, event, CRM, or organization data.

| Table | Grain | Purpose |
|---|---|---|
| `fan_profiles.csv` | synthetic fan | segment, recency, prior value |
| `consent_preferences.csv` | fan preference state | channel eligibility and suppression |
| `campaign_catalog.csv` | campaign | channel, offer, target segment, holdout |
| `campaign_engagements.csv` | message event | delivery, click, conversion, modeled revenue |
| `event_attendance.csv` | attendance record | event engagement and reconciliation |

Identifiers are generated tokens. Revenue is modeled only for attribution workflow demonstration.
