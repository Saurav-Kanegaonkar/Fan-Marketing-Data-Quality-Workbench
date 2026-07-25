# Fan Marketing Data Quality Workbench

## Motivation

Marketing decisions become fragile when campaign response, venue activity, CRM preferences, and warehouse records disagree. This workbench makes those dependencies inspectable: consent before activation, QA before attribution, and controlled measurement before scaling a segment.

## What this project is

A reproducible, privacy-aware marketing-science workbench for a sports-and-events operating context. It combines five source-style synthetic tables, SQL QA checks, Python analysis, Tableau-ready extracts, and an executive decision memo.

## Why this problem matters

An audience that includes suppressed contacts, duplicate conversions, or unverified event attendance can create compliance exposure and misleading ROI. Reliable audience measurement needs warehouse controls and a clear multi-channel decision view.

## Data and privacy approach

The data is deterministic and synthetic: no real fan, customer, event, CRM, or organization data is included. `consent_preferences.csv` represents channel eligibility without contact details. Revenue is modeled solely to demonstrate attribution workflow; it is not financial reporting. See [the data dictionary](data_dictionary.md).

## Rendered evidence

The segment/channel figure supports test prioritization, not causal proof. The QA figure shows controls that must be resolved before activation or executive attribution reporting.

![Segment and channel revenue ranking](docs/images/segment-channel-revenue.png)

![Warehouse QA exceptions](docs/images/warehouse-qa-exceptions.png)

## How the workbench works

1. Generate fan, consent, campaign, engagement, and attendance sources with a fixed seed.
2. Load tables into an in-memory analytical warehouse and execute the same QA logic captured in [SQL](analysis/sql_checks.sql).
3. Produce segment/channel ranking and QA exception outputs for BI consumption.
4. Use a controlled holdout to validate incremental conversion and revenue per targeted fan before scaling.

## What the analysis says

The modeled ranking identifies `Premium Experience` and `Local Loyalist` cells for controlled testing, while the checks identify duplicate event IDs, suppression-precedence conflicts, and unknown check-ins as operational gates. Read the [executive findings](analysis/executive_findings.md).

## Recommendations

- Block outbound audience exports on duplicate-event and suppression-precedence failures.
- Test the highest-ranked eligible cells against a holdout; measure incremental conversion and revenue per targeted fan.
- Publish freshness, duplicate rate, eligible audience, delivery, and attendance-reconciliation metrics as a recurring BI scorecard.

## Repository structure

    data/                 five source-style synthetic tables
    analysis/             plan, portable SQL checks, findings, generated outputs
    scripts/              deterministic source generation and analysis
    docs/images/          rendered evidence for quick inspection

## Run or inspect

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python scripts/build_workbench.py
```

Inspect `analysis/outputs/segment_channel_performance.csv`, `analysis/outputs/warehouse_qa_exceptions.csv`, and `analysis/outputs/executive_summary.txt`.

## Caveats and limitations

This is a training artifact, not a production warehouse, CRM integration, security assessment, or marketing-performance report. Synthetic response propensities are deliberately designed to make segmentation and QA controls observable. Attribution shown here is modeled, not incremental; a holdout or experiment is required for causal claims.
