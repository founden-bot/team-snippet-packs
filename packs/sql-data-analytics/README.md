# SQL & Data Analytics Snippets for Mac

12 production PostgreSQL / Snowflake / BigQuery SQL templates for DataGrip, TablePlus, Postico, psql, dbt, and Hex. Stop retyping window functions and date spines.

- **Audience:** Data analysts, analytics engineers, and backend developers on Mac
- **1-Click Import into Slashtype:** [Import all 12 shortcuts](https://slashtype.co/app/import?pack=sql-data-analytics)
- **Interactive Web Preview:** [slashtype.co/snippet-packs/sql-data-analytics](https://slashtype.co/snippet-packs/sql-data-analytics)
- **Migrate from TextExpander / Alfred / Raycast / Espanso:** [Browser CSV Importer & Savings Calculator](https://slashtype.co/import-snippets)
- **Plans:** Free for 20 snippets on 1 Mac | [$39 once for life (5 Macs)](https://slashtype.co/pricing) | [$240/yr flat Team (up to 25 Macs)](https://slashtype.co/teams)

## Included Files
- `raycast.json` (Raycast & Slashtype JSON)
- `espanso.yml` (Espanso YAML)
- `textexpander.csv` (TextExpander & aText CSV)

## Shortcuts

| Keyword | Name | Preview |
| --- | --- | --- |
| `/sqldedup` | Dedupe latest row per key | WITH ranked AS (   SELECT *,     ROW_NUMBER() OVER (PARTITION BY {cursor}user_id ORDER BY updated_at DESC) AS rn   FROM  |
| `/sqldaily` | Daily count rollup (last 30 days) | SELECT   DATE_TRUNC('day', created_at)::date AS day,   COUNT(*) AS rows,   COUNT(DISTINCT user_id) AS unique_users FROM  |
| `/sqlroll` | 7-day rolling average | SELECT   day,   metric,   ROUND(AVG(metric) OVER (ORDER BY day ROWS BETWEEN 6 PRECEDING AND CURRENT ROW), 2) AS rolling_ |
| `/sqlwow` | Week-over-week growth | WITH weekly AS (   SELECT DATE_TRUNC('week', created_at)::date AS wk, COUNT(*) AS n   FROM {cursor}events   GROUP BY 1 ) |
| `/sqlpct` | Safe division percentage | ROUND(100.0 * {cursor}numerator / NULLIF(denominator, 0), 2) |
| `/sqlfunnel` | Funnel step conversion | SELECT   COUNT(DISTINCT CASE WHEN event = 'visit' THEN user_id END) AS step1_visit,   COUNT(DISTINCT CASE WHEN event = ' |
| `/sqlexp` | EXPLAIN ANALYZE with buffers | EXPLAIN (ANALYZE, BUFFERS, VERBOSE) {cursor} |
| `/sqlsize` | Postgres largest tables | SELECT   relname AS table_name,   pg_size_pretty(pg_total_relation_size(relid)) AS total_size,   n_live_tup AS est_rows  |
| `/sqlaudit` | Null and duplicate column audit | SELECT   COUNT(*) AS total_rows,   COUNT({cursor}col) AS non_null,   COUNT(*) - COUNT(col) AS nulls,   COUNT(DISTINCT co |
| `/sqllocks` | Postgres active queries and locks | SELECT pid, state, NOW() - query_start AS duration, wait_event_type, LEFT(query, 120) AS query FROM pg_stat_activity WHE |
| `/sqlspine` | Generate daily date spine | SELECT d::date AS day FROM generate_series(CURRENT_DATE - INTERVAL '29 days', CURRENT_DATE, INTERVAL '1 day') AS d |
| `/sqlcohort` | Cohort retention skeleton | WITH cohort AS (   SELECT user_id, DATE_TRUNC('week', MIN(created_at))::date AS cohort_wk   FROM {cursor}events GROUP BY |
