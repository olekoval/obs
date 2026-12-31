```sql
SELECT c.relname AS table_name, a.attname AS column_name
FROM pg_catalog.pg_attribute a
JOIN pg_catalog.pg_class c     ON c.oid = a.attrelid
JOIN pg_catalog.pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname = 'core'
  AND c.relkind IN ('r', 'p', 'v', 'm', 'f')
  AND a.attnum > 0
  AND NOT a.attisdropped
  AND (c.relname ~ 'equipment|observation|diagnostic_report'
       OR a.attname ~ 'equipment|^used_'
       OR c.relname ~ '^dim_med_procedures.*(used|equipment)')
ORDER BY 1, a.attnum;
```