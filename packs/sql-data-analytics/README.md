# SQL & Data Analytics Snippets for Mac

12 production PostgreSQL / Snowflake / BigQuery SQL templates for DataGrip, TablePlus, Postico, psql, dbt, and Hex. Stop retyping window functions and date spines.

- **Audience:** Data analysts, analytics engineers, and backend developers on Mac
- **Live browser preview & 1-click import:** [Import into Slashtype](https://slashtype.co/app/import?pack=sql-data-analytics) | [Preview on slashtype.co](https://slashtype.co/snippet-packs/sql-data-analytics)
- **Files in this folder:** [`raycast.json`](./raycast.json), [`espanso.yml`](./espanso.yml), [`textexpander.csv`](./textexpander.csv)

## Shortcuts

### `/sqldedup` - Dedupe latest row per key
```text
WITH ranked AS (
  SELECT *,
    ROW_NUMBER() OVER (PARTITION BY {cursor}user_id ORDER BY updated_at DESC) AS rn
  FROM table_name
)
SELECT * FROM ranked WHERE rn = 1;
```

### `/sqldaily` - Daily count rollup (last 30 days)
```text
SELECT
  DATE_TRUNC('day', created_at)::date AS day,
  COUNT(*) AS rows,
  COUNT(DISTINCT user_id) AS unique_users
FROM {cursor}events
WHERE created_at >= NOW() - INTERVAL '30 days'
GROUP BY 1
ORDER BY 1 DESC;
```

### `/sqlroll` - 7-day rolling average
```text
SELECT
  day,
  metric,
  ROUND(AVG(metric) OVER (ORDER BY day ROWS BETWEEN 6 PRECEDING AND CURRENT ROW), 2) AS rolling_7d
FROM {cursor}daily_metrics
ORDER BY day DESC;
```

### `/sqlwow` - Week-over-week growth
```text
WITH weekly AS (
  SELECT DATE_TRUNC('week', created_at)::date AS wk, COUNT(*) AS n
  FROM {cursor}events
  GROUP BY 1
)
SELECT
  wk,
  n,
  LAG(n) OVER (ORDER BY wk) AS prev_wk,
  ROUND(100.0 * (n - LAG(n) OVER (ORDER BY wk)) / NULLIF(LAG(n) OVER (ORDER BY wk), 0), 1) AS wow_pct
FROM weekly
ORDER BY wk DESC;
```

### `/sqlpct` - Safe division percentage
```text
ROUND(100.0 * {cursor}numerator / NULLIF(denominator, 0), 2)
```

### `/sqlfunnel` - Funnel step conversion
```text
SELECT
  COUNT(DISTINCT CASE WHEN event = 'visit' THEN user_id END) AS step1_visit,
  COUNT(DISTINCT CASE WHEN event = 'signup' THEN user_id END) AS step2_signup,
  COUNT(DISTINCT CASE WHEN event = 'paid' THEN user_id END) AS step3_paid
FROM {cursor}analytics_events
WHERE created_at >= NOW() - INTERVAL '30 days';
```

### `/sqlexp` - EXPLAIN ANALYZE with buffers
```text
EXPLAIN (ANALYZE, BUFFERS, VERBOSE)
{cursor}
```

### `/sqlsize` - Postgres largest tables
```text
SELECT
  relname AS table_name,
  pg_size_pretty(pg_total_relation_size(relid)) AS total_size,
  n_live_tup AS est_rows
FROM pg_stat_user_tables
ORDER BY pg_total_relation_size(relid) DESC
LIMIT 20;
```

### `/sqlaudit` - Null and duplicate column audit
```text
SELECT
  COUNT(*) AS total_rows,
  COUNT({cursor}col) AS non_null,
  COUNT(*) - COUNT(col) AS nulls,
  COUNT(DISTINCT col) AS distinct_vals
FROM table_name;
```

### `/sqllocks` - Postgres active queries and locks
```text
SELECT pid, state, NOW() - query_start AS duration, wait_event_type, LEFT(query, 120) AS query
FROM pg_stat_activity
WHERE state <> 'idle'
ORDER BY duration DESC;
```

### `/sqlspine` - Generate daily date spine
```text
SELECT d::date AS day
FROM generate_series(CURRENT_DATE - INTERVAL '29 days', CURRENT_DATE, INTERVAL '1 day') AS d
```

### `/sqlcohort` - Cohort retention skeleton
```text
WITH cohort AS (
  SELECT user_id, DATE_TRUNC('week', MIN(created_at))::date AS cohort_wk
  FROM {cursor}events GROUP BY 1
)
SELECT
  c.cohort_wk,
  ((DATE_TRUNC('week', e.created_at)::date - c.cohort_wk) / 7) AS wk_num,
  COUNT(DISTINCT e.user_id) AS active_users
FROM cohort c
JOIN events e USING (user_id)
GROUP BY 1, 2
ORDER BY 1 DESC, 2;
```

---
Licensed under [CC BY 4.0](../../LICENSE) by [Slashtype](https://slashtype.co). Sync across 5 Macs for [$39 once](https://slashtype.co/pricing) or 25 team Macs for [$240/yr flat](https://slashtype.co/teams).
