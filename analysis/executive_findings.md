# Executive findings

## What the synthetic analysis shows

- `Premium Experience` and `Local Loyalist` are intentionally modeled with stronger conversion propensity; this is a test-prioritization hypothesis, not a claim about real fans.
- Three duplicated engagement IDs can inflate attribution if event-level deduplication is absent.
- Suppressed fans retaining opt-ins show why a suppression table must take precedence over channel flags.
- Unknown venue check-ins should not feed fan-value scoring until reconciled.

## Recommendations

1. Block audience activation when duplicate-event or suppression-precedence checks fail.
2. Test high-ranked eligible segment/channel cells against a holdout; evaluate incremental conversion and revenue per targeted fan.
3. Publish a BI scorecard for freshness, duplicate rate, eligible audience, delivery, and uncertain check-ins.
4. Retain only ID, permitted channel, segment version, consent timestamp, and lineage in analytical audience exports.
