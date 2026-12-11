```sql
WITH latest_services AS (
    -- 1. Відбираємо по одному найсвіжішому запису для кожного унікального коду послуги (service_number)
    SELECT DISTINCT ON (service_number)
           service_number,
           name,
           date_from
      FROM analytics.ref_pmg_coefficients_services
     WHERE year = 2026
       AND is_current = 'Y'
       AND packet_number = '9'
       AND name IN (
           'Ендоскопія урологічна/гінекологічна',
           'Ендоскопія гастроінтестінальна',
           'Ендоскопія органів дихання та ЛОР-органів'
       )
     -- 2. Спочатку групуємо за service_number (обов'язкова вимога DISTINCT ON),
     --    а всередині кожного коду ставимо найновішу дату date_from на перше місце
     ORDER BY service_number, date_from DESC
)
-- 3. Фінальний вивід: забираємо тільки потрібні поля, відкидаючи службове date_from
SELECT service_number,
       name
  FROM latest_services
 ORDER BY service_number;
```

[[service_AMB_events.pdf]]