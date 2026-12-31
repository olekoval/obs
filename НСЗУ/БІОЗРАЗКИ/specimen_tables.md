# Таблиці обліку біозразків (схема core)

| № | Таблиця | Призначення |
|---|---|---|
| 1 | `dim_med_specimens` | Зразок: тип, статус, забір, приймання, заклад, пацієнт |
| 2 | `dim_med_specimens_container` | Контейнер, домішки, кількість |
| 3 | `dim_med_specimens_request` | Посилання на направлення |
| 4 | `dim_med_specimens_parent` | Посилання на батьківський зразок |
| 5 | `dim_med_specimens_type_coding` | Код типу зразка |
| 6 | `dim_med_specimens_status_reason_coding` | Код причини зміни статусу |
| 7 | `dim_med_specimens_collection_body_site_coding` | Код ділянки тіла, з якої взято зразок |
| 8 | `dim_med_specimens_collection_method_coding` | Код методу забору |
| 9 | `dim_med_specimens_collection_fasting_status_codeable_concept_c` | Код стану натще під час забору |
| 10 | `dim_med_specimens_condition_coding` | Код стану зразка |
| 11 | `dim_med_specimens_container_type_coding` | Код типу контейнера |
| 12 | `dim_med_specimens_container_additive_codeable_concept_coding` | Код домішки в контейнері |
| 13 | `dim_med_specimens_collection_collector_identifier_type_coding` | Тип посилання на виконавця забору |
| 14 | `dim_med_specimens_collection_procedure_identifier_type_coding` | Тип посилання на процедуру |
| 15 | `dim_med_specimens_context_identifier_type_coding` | Тип посилання на взаємодію |
| 16 | `dim_med_specimens_managing_organization_identifier_type_coding` | Тип посилання на заклад |
| 17 | `dim_med_specimens_parent_identifier_type_coding` | Тип посилання на батьківський зразок |
| 18 | `dim_med_specimens_registered_by_identifier_type_coding` | Тип посилання на особу, яка зареєструвала зразок |
| 19 | `dim_med_specimens_request_identifier_type_coding` | Тип посилання на направлення |
| 20 | `dim_med_specimens_signed_content_links` | Посилання на підписаний вміст |

Призначення визначені за назвами таблиць і колонок, на даних не перевірені.

**Чого не знайдено:** посилання на зразок із діагностичних звітів, спостережень і направлень, а також явної колонки з номером зразка.
