# Медичні вироби в ЕМЗ: передача контексту для нового проєкту

Станом на 01.01.2027.

## 1. Як працювати
- Мова спілкування: українська.
- СУБД: PostgreSQL (pgAdmin / DBeaver), схема `core`.
- Доступу до даних виробів ще немає. Є ER-діаграми та системний каталог.
- Коли в скрипті багато змін, давати **повну виправлену версію**.
- Припущення позначати окремо від перевіреного.

## 2. Завдання
Вивантажити всі ЕМЗ за період, у яких використовувались медичні вироби, з прив’язкою до пацієнта і до виробу. Поточний скрипт охоплює лише процедури.

## 3. Лист НСЗУ про асоційовані медичні вироби (№ 26663/10-15-26 від 17.11.2026)
- Асоційовані вироби: коронарні та периферичні стенти, інтраокулярні лінзи, компоненти ендопротезів суглобів, визначені переліком катетери (перелік: додаток 3 до Порядку, наказ МОЗ № 1598).
- Тип виробу: код EMDN за НК 031:2024.
- Лікар: обліковує взаємодію та процедуру; створює або використовує запис про виріб; у процедурі вказує посилання на виріб і дію; при імплантації, прикріпленні, експлантації, відкріпленні створює зв’язок із пацієнтом (дата, ділянка, статус). Проблеми фіксуються окремим записом.
- Вироби поза переліком можна зазначати текстом.
- Перехідний період діяв до 31.12.2026. Щодо послуг з 01.01.2027 НСЗУ перевіряє наявність, повноту та коректність записів як критерій зарахування до звіту. Перелік кодів виробів, інтервенцій і пакетів НСЗУ мала довести до 01.01.2027: чи отриманий, невідомо.
- Медичне обладнання (багаторазове) це окрема тема, сюди не входить.

## 4. Групи таблиць
| Група | Призначення | К-сть |
|---|---|---|
| devices | Конкретна одиниця виробу: тип, назва, виробник, партія, серійний номер, статус | 14 |
| device_associations | Зв’язок виробу з пацієнтом: дата, анатомічна ділянка, статус (імплантований, прикріплений, вилучений, відкріплений) | 8 |
| detected_issues | Виявлені проблеми з виробом: несправності, ускладнення тощо | 9 |
| procedures_focal_device | Посилання з процедури на виріб і дія з ним | 3 |
| device_requests | Призначення (рецепт) на медичний виріб | 19 |
| device_dispenses | Видача медичного виробу | 10 |
| **Разом** | | **63** |

| Група | Таблиця | Приєднується до (за назвами) |
|---|---|---|
| devices | `dim_med_devices` | головна таблиця |
| devices | `dim_med_devices_context_identifier_type_coding` | `dim_med_devices` |
| devices | `dim_med_devices_definition_identifier_type_coding` | `dim_med_devices` |
| devices | `dim_med_devices_identifier` | `dim_med_devices` |
| devices | `dim_med_devices_identifier_type_coding` | `dim_med_devices_identifier` |
| devices | `dim_med_devices_name` | `dim_med_devices` |
| devices | `dim_med_devices_parent_identifier_type_coding` | `dim_med_devices` |
| devices | `dim_med_devices_property` | `dim_med_devices` |
| devices | `dim_med_devices_property_code_coding` | `dim_med_devices_property` |
| devices | `dim_med_devices_recorder_identifier_type_coding` | `dim_med_devices` |
| devices | `dim_med_devices_recorder_legal_entity_identifier_type_coding` | `dim_med_devices` |
| devices | `dim_med_devices_report_origin_coding` | `dim_med_devices` |
| devices | `dim_med_devices_status_reason_coding` | `dim_med_devices` |
| devices | `dim_med_devices_type_coding` | `dim_med_devices` |
| device_associations | `dim_med_device_associations` | головна таблиця |
| device_associations | `dim_med_device_associations_body_site_coding` | `dim_med_device_associations` |
| device_associations | `dim_med_device_associations_context_identifier_type_coding` | `dim_med_device_associations` |
| device_associations | `dim_med_device_associations_device_identifier_type_coding` | `dim_med_device_associations` |
| device_associations | `dim_med_device_associations_recorder_identifier_type_coding` | `dim_med_device_associations` |
| device_associations | `dim_med_device_associations_recorder_legal_entity_identifier_t` | `dim_med_device_associations` |
| device_associations | `dim_med_device_associations_report_origin_coding` | `dim_med_device_associations` |
| device_associations | `dim_med_device_associations_status_reason_coding` | `dim_med_device_associations` |
| detected_issues | `dim_med_detected_issues` | головна таблиця |
| detected_issues | `dim_med_detected_issues_author_identifier_type_coding` | `dim_med_detected_issues` |
| detected_issues | `dim_med_detected_issues_code_coding` | `dim_med_detected_issues` |
| detected_issues | `dim_med_detected_issues_encounter_identifier_type_coding` | `dim_med_detected_issues` |
| detected_issues | `dim_med_detected_issues_implicated_identifier_type_coding` | `dim_med_detected_issues` |
| detected_issues | `dim_med_detected_issues_recorder_identifier_type_coding` | `dim_med_detected_issues` |
| detected_issues | `dim_med_detected_issues_recorder_legal_entity_identifier_type_` | `dim_med_detected_issues` |
| detected_issues | `dim_med_detected_issues_status_reason_coding` | `dim_med_detected_issues` |
| detected_issues | `dim_med_detected_issues_subject_identifier_type_coding` | `dim_med_detected_issues` |
| procedures_focal_device | `dim_med_procedures_focal_device` | таблиця процедур (немає у вибірці) |
| procedures_focal_device | `dim_med_procedures_focal_device_action_coding` | `dim_med_procedures_focal_device` |
| procedures_focal_device | `dim_med_procedures_focal_device_manipulated_identifier_type_co` | `dim_med_procedures_focal_device` |
| device_requests | `dim_med_device_requests` | головна таблиця |
| device_requests | `dim_med_device_requests_based_on` | `dim_med_device_requests` |
| device_requests | `dim_med_device_requests_based_on_identifier_type_coding` | `dim_med_device_requests_based_on` |
| device_requests | `dim_med_device_requests_code_coding` | `dim_med_device_requests` |
| device_requests | `dim_med_device_requests_code_reference_identifier_type_coding` | `dim_med_device_requests` |
| device_requests | `dim_med_device_requests_encounter_identifier_type_coding` | `dim_med_device_requests` |
| device_requests | `dim_med_device_requests_parameter` | `dim_med_device_requests` |
| device_requests | `dim_med_device_requests_parameter_code_coding` | `dim_med_device_requests_parameter` |
| device_requests | `dim_med_device_requests_parameter_value_codeable_concept_codin` | `dim_med_device_requests_parameter` |
| device_requests | `dim_med_device_requests_performer_identifier_type_coding` | `dim_med_device_requests` |
| device_requests | `dim_med_device_requests_program_identifier_type_coding` | `dim_med_device_requests` |
| device_requests | `dim_med_device_requests_reason` | `dim_med_device_requests` |
| device_requests | `dim_med_device_requests_reason_identifier_type_coding` | `dim_med_device_requests_reason` |
| device_requests | `dim_med_device_requests_requester_identifier_type_coding` | `dim_med_device_requests` |
| device_requests | `dim_med_device_requests_requester_legal_entity_identifier_type` | `dim_med_device_requests` |
| device_requests | `dim_med_device_requests_signed_content_links` | `dim_med_device_requests` |
| device_requests | `dim_med_device_requests_status_reason_coding` | `dim_med_device_requests` |
| device_requests | `dim_med_device_requests_supporting_info` | `dim_med_device_requests` |
| device_requests | `dim_med_device_requests_supporting_info_identifier_type_coding` | `dim_med_device_requests_supporting_info` |
| device_dispenses | `dim_med_device_dispenses` | головна таблиця |
| device_dispenses | `dim_med_device_dispenses_based_on_identifier_type_coding` | `dim_med_device_dispenses` |
| device_dispenses | `dim_med_device_dispenses_details` | `dim_med_device_dispenses` |
| device_dispenses | `dim_med_device_dispenses_details_device_identifier_type_coding` | `dim_med_device_dispenses_details` |
| device_dispenses | `dim_med_device_dispenses_details_program_device_identifier_typ` | `dim_med_device_dispenses_details` |
| device_dispenses | `dim_med_device_dispenses_location_identifier_type_coding` | `dim_med_device_dispenses` |
| device_dispenses | `dim_med_device_dispenses_performer_identifier_type_coding` | `dim_med_device_dispenses` |
| device_dispenses | `dim_med_device_dispenses_performer_legal_entity_identifier_typ` | `dim_med_device_dispenses` |
| device_dispenses | `dim_med_device_dispenses_program_identifier_type_coding` | `dim_med_device_dispenses` |
| device_dispenses | `dim_med_device_dispenses_signed_content_links` | `dim_med_device_dispenses` |

## 5. Зв’язки (виведені з назв, на даних не перевірені)
- Первинний ключ, судячи з індексів: `(sid, date_from)`. Версії рядків: `date_from`, `date_to`, `is_current`.
- `is_current = 'Y'` працює для `dim_med_procedures` (запит повернув непорожній результат).
- Дочірня таблиця до головної: за `id`. Вкладена: `id` та `arr_pk_parent = arr_pk`.
- `procedures.id = procedures_focal_device.id`
- `focal_device.manipulated_identifier_value = devices.id`
- `devices.id = device_associations.device_identifier_value`
- `procedures.encounter_identifier_value = encounters.id`
- `devices.parent_identifier_value` ймовірно веде на `devices.id`; `detected_issues.implicated_identifier_value` ймовірно на виріб; `device_dispenses.based_on_identifier_value` на `device_requests` (середня певність).

### Поля focal_device
- `id`: процедура.
- `arr_indx`: номер елемента масиву.
- `arr_pk`: ключ рядка «виріб і дія в процедурі», не ідентифікатор виробу.
- `manipulated_identifier_value`: виріб.
- `action_text`: вільний текст дії; коди дії в `…focal_device_action_coding`.
- Припущення: один рядок на кожен виріб у процедурі.

## 6. Переклади полів (документи «Рекомендовані переклади»)
- Procedure: `performed_date_time` дата та час проведення; `performed_period` початок і кінець; `status` статус; `primary_source` ознака первинного джерела (False: історичні дані); `code` код послуги; `used_codes` проведено з використанням; `explanatory_letter` обґрунтування помилкового внесення; `managing_organization` ідентифікатор НМП.
- Encounter: `date` дата взаємодії (у сховищі, ймовірно, `kwd_date`); `class` клас взаємодії.
- `focal_device` у документі перекладів відсутнє.
- Процедуру можна створити окремо від пакета взаємодії (метод Create Procedure), тоді посилання на взаємодію немає. Джерело: [Технічні вимоги до МІС, наказ НСЗУ № 138 від 20.03.2026](https://ehealth.gov.ua/wp-content/uploads/2026/03/v.37-MIS-Tehnichni-vymogy-v-redaktsii-nakazu-NSZU-138-vid-20.03.2026.pdf) та файл перекладів.
- Сторінка полів Procedure: https://e-health-ua.atlassian.net/wiki/spaces/EH/pages/1698627619/Procedure

## 7. Чинна версія скрипту `emz_med_devices.sql`
Користувач вирішив поки залишитися на ній.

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

### Логіка та обмеження
- `JOIN focal_device` залишає лише процедури із записом про виріб. Вироби лише в тексті або `used_codes` не потраплять.
- Рядок: процедура + виріб + зв’язок виробу. Процедури рахувати як `count(DISTINCT procedure_id)`.
- `device_associations` приєднується за виробом, а не за процедурою: можуть підтягнутися інші та пізніші події.
- Статуси не фільтруються. `primary_source = false` не виключені.
- `a.subject` треба звірити з `patient_id`.
- Дата: `date_time`, інакше кінець періоду, інакше початок (правило «за завершенням» із замовником не погоджене).
- Процедури без жодної з трьох дат не потрапляють.
- Межі доби залежать від часового поясу сесії (`SET TIME ZONE 'Europe/Kyiv';`).

### Варіант, який обговорювали, але не прийняли
Якщо всі три дати порожні, брати `e.kwd_date`: `COALESCE(p.performed_date_time, p.performed_period_end, p.performed_period_start, e.kwd_date)`, умову періоду перенести в `WHERE`, додати колонку `date_source`. Потребує погодження із замовником.

## 8. Отримані результати
- Актуальних процедур без `performed_date_time`, `performed_period_start`, `performed_period_end`: **14333** (серед усіх процедур, не лише з виробами).
- Скільки з них мають вироби, статуси та дату взаємодії: ще невідомо.

## 9. Перевірки після відкриття доступу
```sql
-- Процедури без дат: статуси, джерело, наявність виробу, дата взаємодії
SELECT p.status, p.primary_source,
       count(*) AS procedures,
       count(*) FILTER (WHERE EXISTS (
           SELECT 1 FROM core.dim_med_procedures_focal_device fd
           WHERE fd.id = p.id AND fd.is_current = 'Y')) AS with_device,
       count(e.kwd_date) AS with_encounter_date
FROM core.dim_med_procedures p
LEFT JOIN core.dim_med_encounters e
       ON e.id = p.encounter_identifier_value AND e.is_current = 'Y'
WHERE p.is_current = 'Y'
  AND p.performed_date_time IS NULL
  AND p.performed_period_start IS NULL
  AND p.performed_period_end IS NULL
GROUP BY 1, 2
ORDER BY 3 DESC;

-- Скільки виробів на процедуру
SELECT n, count(*) AS procedures
FROM (SELECT id, count(*) AS n
      FROM core.dim_med_procedures_focal_device
      WHERE is_current = 'Y'
      GROUP BY id) t
GROUP BY n
ORDER BY n;
```
Також: пробний запуск за один день; чи порожні `action_codes` (перевірка `arr_pk`); значення статусів; збіг `subject` і `patient_id`; що лежить у `device_associations.context_identifier_value`.

## 10. Відкриті питання
- Які ЕМЗ потрібні крім процедур (виписки, взаємодії)?
- За якою датою період і чи можна брати дату взаємодії?
- Чи включати `primary_source = false`, які статуси виключати?
- Які дані пацієнта потрібні (ідентифікатор чи персональні)?
- Чи всі вироби потрапляють у `focal_device`?

## 11. Доступ
Список для адміністратора: `tables_access.xlsx`, 67 таблиць. Черговість 1 (лише читання): `dim_med_procedures`, `dim_med_procedures_focal_device`, `dim_med_procedures_focal_device_action_coding`, `dim_med_encounters`, `dim_med_devices`, `dim_med_devices_type_coding`, `dim_med_devices_name`, `dim_med_device_associations`. Чи переданий список, невідомо.

## Додаток. Колонки таблиць
Службові колонки `sid, date_from, date_to, is_current, etl_sid, row_hash, load_ts, modify_ts` опущені (де вони є).

- **dim_med_procedures**: id, based_on_identifier_type_text, based_on_identifier_value, category_text, code_display_value, code_identifier_type_text, code_identifier_value, division_display_value, division_identifier_value, encounter_identifier_value, explanatory_letter, inserted_at, inserted_by, managing_organization_display_value, managing_organization_identifier_type_text, managing_organization_identifier_value, note, origin_episode_identifier_value, outcome_text, paper_referral_note, paper_referral_requester_employee_name, paper_referral_requester_legal_entity_edrpou, paper_referral_requester_legal_entity_name, paper_referral_requisition, paper_referral_service_request_date, patient_id, performed_date_time, primary_source, recorded_by_display_value, recorded_by_identifier_type_text, recorded_by_identifier_value, source_performer_display_value, source_performer_identifier_type_text, source_performer_identifier_value, source_report_origin_text, status, status_reason_text, updated_at, updated_by, origin_episode_display_value, origin_episode_identifier_type_text, performed_period_end, performed_period_start
- **dim_med_encounters**: id, cancellation_reason_text, class_code, class_system, kwd_date, division_display_value, division_identifier_value, episode_display_value, episode_identifier_value, explanatory_letter, hospitalization_admit_source_text, hospitalization_destination_display_value, hospitalization_destination_identifier_type_text, hospitalization_destination_identifier_value, hospitalization_pre_admission_identifier, incoming_referral_display_value, incoming_referral_identifier_type_text, incoming_referral_identifier_value, inserted_at, inserted_by, managing_organization_display_value, managing_organization_identifier_value, origin_episode_identifier_value, paper_referral_note, paper_referral_requester_employee_name, paper_referral_requester_legal_entity_edrpou, paper_referral_requester_legal_entity_name, paper_referral_requisition, paper_referral_service_request_date, patient_id, performer_display_value, performer_identifier_value, prescriptions, priority_text, status, type_text, updated_at, updated_by, visit_identifier_value, division_identifier_type_text, episode_identifier_type_text, origin_episode_display_value, origin_episode_identifier_type_text, performer_identifier_type_text, period_end, period_start
- **dim_med_patients**: id, death_date, inserted_at, inserted_by, migrated, preperson, status, updated_at, updated_by, verification_status
- **dim_rpt_persons**: id, birth_date, death_date, addresses, inserted_at, updated_at, gender, is_active, status, nhs_request_number, nhs_request_comment, verification_status
- **dim_med_detected_issues**: id, author_display_value, author_identifier_value, code_text, context_episode_id, encounter_identifier_value, identified_date_time, implicated_identifier_value, inserted_at, inserted_by, patient_id, primary_source, recorder_display_value, recorder_identifier_value, recorder_legal_entity_display_value, recorder_legal_entity_identifier_value, status, status_reason_text, subject_identifier_value, updated_at, updated_by
- **dim_med_detected_issues_author_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_detected_issues_code_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_detected_issues_encounter_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_detected_issues_implicated_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_detected_issues_recorder_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_detected_issues_recorder_legal_entity_identifier_type_**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_detected_issues_status_reason_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_detected_issues_subject_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_associations**: id, association_date, body_site_text, context_episode_id, context_identifier_type_text, context_identifier_value, device_identifier_type_text, device_identifier_value, explanatory_letter, inserted_at, inserted_by, primary_source, recorded, recorder_display_value, recorder_identifier_type_text, recorder_identifier_value, recorder_legal_entity_display_value, recorder_legal_entity_identifier_value, status, status_reason_text, subject, updated_at, updated_by
- **dim_med_device_associations_body_site_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_associations_context_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_associations_device_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_associations_recorder_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_associations_recorder_legal_entity_identifier_t**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_associations_report_origin_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_associations_status_reason_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_dispenses**: id, based_on_identifier_value, inserted_at, inserted_by, location_display_value, location_identifier_value, note, payment_amount, payment_id, performer_display_value, performer_identifier_value, performer_legal_entity_display_value, performer_legal_entity_identifier_value, program_display_value, program_identifier_value, status, subject, updated_at, updated_by, when_handed_over
- **dim_med_device_dispenses_based_on_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_dispenses_details**: id, arr_indx, arr_pk, device_identifier_value, discount_amount, program_device_identifier_value, quantity_code, quantity_system, quantity_unit, quantity_value, reimbursement_amount, sell_price
- **dim_med_device_dispenses_details_device_identifier_type_coding**: id, arr_indx, arr_indx_parent, arr_pk, arr_pk_parent, code, kwd_system
- **dim_med_device_dispenses_details_program_device_identifier_typ**: id, arr_indx, arr_indx_parent, arr_pk, arr_pk_parent, code, kwd_system
- **dim_med_device_dispenses_location_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_dispenses_performer_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_dispenses_performer_legal_entity_identifier_typ**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_dispenses_program_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_dispenses_signed_content_links**: id, arr_indx, arr_pk, field_array
- **dim_med_device_requests**: id, authored_on, code_text, context_episode_id, dispense_valid_to, encounter_display_value, encounter_identifier_type_text, encounter_identifier_value, inserted_at, inserted_by, intent, note, occurrence_period_end, occurrence_period_start, program_display_value, program_identifier_type_text, program_identifier_value, quantity_code, quantity_system, quantity_unit, quantity_value, requester_display_value, requester_identifier_type_text, requester_identifier_value, requester_legal_entity_display_value, requester_legal_entity_identifier_value, requisition, status, status_reason_text, subject, updated_at, updated_by, verification_code, code_reference_identifier_value, inform_with, performer_identifier_value, priority
- **dim_med_device_requests_based_on**: id, arr_indx, arr_pk, identifier_value
- **dim_med_device_requests_based_on_identifier_type_coding**: id, arr_indx, arr_indx_parent, arr_pk, arr_pk_parent, code, kwd_system
- **dim_med_device_requests_code_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_requests_code_reference_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_requests_encounter_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_requests_parameter**: id, arr_indx, arr_pk, value_boolean, value_codeable_concept_text, value_string
- **dim_med_device_requests_parameter_code_coding**: id, arr_indx, arr_indx_parent, arr_pk, arr_pk_parent, code, kwd_system
- **dim_med_device_requests_parameter_value_codeable_concept_codin**: id, arr_indx, arr_indx_parent, arr_pk, arr_pk_parent, code, kwd_system
- **dim_med_device_requests_performer_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_requests_program_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_requests_reason**: id, arr_indx, arr_pk, display_value, identifier_type_text, identifier_value
- **dim_med_device_requests_reason_identifier_type_coding**: id, arr_indx, arr_indx_parent, arr_pk, arr_pk_parent, code, kwd_system
- **dim_med_device_requests_requester_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_requests_requester_legal_entity_identifier_type**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_requests_signed_content_links**: id, arr_indx, arr_pk, field_array
- **dim_med_device_requests_status_reason_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_device_requests_supporting_info**: id, arr_indx, arr_pk, identifier_value
- **dim_med_device_requests_supporting_info_identifier_type_coding**: id, arr_indx, arr_indx_parent, arr_pk, arr_pk_parent, code, kwd_system
- **dim_med_devices**: id, context_episode_id, context_identifier_type_text, context_identifier_value, definition_identifier_value, expiration_date, explanatory_letter, inserted_at, inserted_by, lot_number, manufacture_date, manufacturer, model_number, note, parent_identifier_value, primary_source, recorder_display_value, recorder_identifier_type_text, recorder_identifier_value, recorder_legal_entity_display_value, recorder_legal_entity_identifier_value, serial_number, status, status_reason_text, subject, type_text, updated_at, updated_by
- **dim_med_devices_context_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_devices_definition_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_devices_identifier**: id, arr_indx, arr_pk, type_text, kwd_value
- **dim_med_devices_identifier_type_coding**: id, arr_indx, arr_indx_parent, arr_pk, arr_pk_parent, code, kwd_system
- **dim_med_devices_name**: id, arr_indx, arr_pk, kwd_type, kwd_value
- **dim_med_devices_parent_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_devices_property**: id, arr_indx, arr_pk, value_string
- **dim_med_devices_property_code_coding**: id, arr_indx, arr_indx_parent, arr_pk, arr_pk_parent, code, kwd_system
- **dim_med_devices_recorder_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_devices_recorder_legal_entity_identifier_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_devices_report_origin_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_devices_status_reason_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_devices_type_coding**: id, arr_indx, arr_pk, code, kwd_system
- **dim_med_procedures_focal_device**: id, arr_indx, arr_pk, action_text, manipulated_identifier_type_text, manipulated_identifier_value
- **dim_med_procedures_focal_device_action_coding**: id, arr_indx, arr_indx_parent, arr_pk, arr_pk_parent, code, kwd_system
- **dim_med_procedures_focal_device_manipulated_identifier_type_co**: id, arr_indx, arr_indx_parent, arr_pk, arr_pk_parent, code, kwd_system
