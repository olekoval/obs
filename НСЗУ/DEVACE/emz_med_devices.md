

```sql
-- Процедури з медичними виробами за період (чернетка, на даних не перевірена)
-- Припущення: актуальна версія рядка має is_current = 'Y'.
WITH params AS (
    SELECT DATE '2026-12-01' AS d_from,   -- змініть період
           DATE '2027-01-01' AS d_to      -- не включно
)
SELECT
    p.id                          AS procedure_id,
    p.status                      AS procedure_status,
    COALESCE(p.performed_date_time, p.performed_period_end, p.performed_period_start) AS performed_at,
    p.performed_period_start,
    p.performed_period_end,
    p.primary_source,
    p.code_display_value          AS procedure_name,
    p.managing_organization_display_value AS organization,
    p.patient_id,
    e.id                          AS encounter_id,
    e.class_code                  AS encounter_class,
    fd.action_text,
    ac.action_codes,
    fd.manipulated_identifier_value AS device_id,
    d.status                      AS device_status,
    tc.device_type_codes,          -- коди EMDN
    nm.device_names,
    d.manufacturer, d.model_number, d.lot_number, d.serial_number,
    a.id                          AS association_id,
    a.status                      AS association_status,
    a.association_date,
    a.body_site_text,
    a.subject                     AS association_subject  -- звірте з patient_id
FROM params
JOIN core.dim_med_procedures p
  ON p.is_current = 'Y'
 AND COALESCE(p.performed_date_time, p.performed_period_end, p.performed_period_start) >= params.d_from
 AND COALESCE(p.performed_date_time, p.performed_period_end, p.performed_period_start) <  params.d_to
JOIN core.dim_med_procedures_focal_device fd
  ON fd.id = p.id AND fd.is_current = 'Y'
LEFT JOIN core.dim_med_encounters e
  ON e.id = p.encounter_identifier_value AND e.is_current = 'Y'
LEFT JOIN core.dim_med_devices d
  ON d.id = fd.manipulated_identifier_value AND d.is_current = 'Y'
LEFT JOIN core.dim_med_device_associations a
  ON a.device_identifier_value = d.id AND a.is_current = 'Y'
LEFT JOIN LATERAL (
    SELECT string_agg(DISTINCT c.code, '; ') AS action_codes
    FROM core.dim_med_procedures_focal_device_action_coding c
    WHERE c.id = fd.id AND c.arr_pk_parent = fd.arr_pk AND c.is_current = 'Y'
) ac ON TRUE
LEFT JOIN LATERAL (
    SELECT string_agg(DISTINCT t.code, '; ') AS device_type_codes
    FROM core.dim_med_devices_type_coding t
    WHERE t.id = d.id AND t.is_current = 'Y'
) tc ON TRUE
LEFT JOIN LATERAL (
    SELECT string_agg(DISTINCT n.kwd_value, '; ') AS device_names
    FROM core.dim_med_devices_name n
    WHERE n.id = d.id AND n.is_current = 'Y'
) nm ON TRUE
ORDER BY performed_at, p.id;
```
