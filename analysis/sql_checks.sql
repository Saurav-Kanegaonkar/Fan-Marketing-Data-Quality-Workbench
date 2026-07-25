-- Portable warehouse QA checks for a Snowflake/Tableau-style marketing workflow.
SELECT engagement_id, COUNT(*) AS duplicate_rows FROM campaign_engagements GROUP BY engagement_id HAVING COUNT(*) > 1;
SELECT fan_id, suppression_reason FROM consent_preferences WHERE suppression_reason <> '' AND (email_opt_in = '1' OR sms_opt_in = '1' OR push_opt_in = '1');
SELECT p.segment, c.channel, COUNT(*) AS audience, ROUND(100.0 * SUM(CAST(e.clicked AS INTEGER)) / NULLIF(SUM(CAST(e.delivered AS INTEGER)), 0), 1) AS ctr_pct, ROUND(SUM(CAST(e.revenue_usd AS REAL)), 2) AS attributed_revenue FROM campaign_engagements e JOIN fan_profiles p USING (fan_id) JOIN campaign_catalog c USING (campaign_id) GROUP BY p.segment, c.channel ORDER BY attributed_revenue DESC;
