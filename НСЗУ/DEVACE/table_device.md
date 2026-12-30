
```sql
SELECT c.relname AS table_name,
a.attnum AS position,
a.attname AS column_name,
format_type(a.atttypid, a.atttypmod) AS data_type
FROM pg_catalog.pg_attribute a
JOIN pg_catalog.pg_class c ON c.oid = a.attrelid
JOIN pg_catalog.pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname = 'core'
AND c.relname ~ '^dim_med_(device|detected_issues|procedures_focal_device)'
AND a.attnum > 0
AND NOT a.attisdropped
ORDER BY c.relname, a.attnum;
```

