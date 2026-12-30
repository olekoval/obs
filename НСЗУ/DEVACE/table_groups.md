# Розподіл таблиць схеми core за групами

| Група | К-сть |
|---|---|
| devices | 14 |
| device_associations | 8 |
| detected_issues | 9 |
| procedures_focal_device | 3 |
| device_requests | 19 |
| device_dispenses | 10 |
| **Разом** | **63** |

| Група                   | Таблиця                                                          | Приєднується до (за назвами)              |
| ----------------------- | ---------------------------------------------------------------- | ----------------------------------------- |
| devices                 | `dim_med_devices`                                                | головна таблиця                           |
| devices                 | `dim_med_devices_context_identifier_type_coding`                 | `dim_med_devices`                         |
| devices                 | `dim_med_devices_definition_identifier_type_coding`              | `dim_med_devices`                         |
| devices                 | `dim_med_devices_identifier`                                     | `dim_med_devices`                         |
| devices                 | `dim_med_devices_identifier_type_coding`                         | `dim_med_devices_identifier`              |
| devices                 | `dim_med_devices_name`                                           | `dim_med_devices`                         |
| devices                 | `dim_med_devices_parent_identifier_type_coding`                  | `dim_med_devices`                         |
| devices                 | `dim_med_devices_property`                                       | `dim_med_devices`                         |
| devices                 | `dim_med_devices_property_code_coding`                           | `dim_med_devices_property`                |
| devices                 | `dim_med_devices_recorder_identifier_type_coding`                | `dim_med_devices`                         |
| devices                 | `dim_med_devices_recorder_legal_entity_identifier_type_coding`   | `dim_med_devices`                         |
| devices                 | `dim_med_devices_report_origin_coding`                           | `dim_med_devices`                         |
| devices                 | `dim_med_devices_status_reason_coding`                           | `dim_med_devices`                         |
| devices                 | `dim_med_devices_type_coding`                                    | `dim_med_devices`                         |
| device_associations     | `dim_med_device_associations`                                    | головна таблиця                           |
| device_associations     | `dim_med_device_associations_body_site_coding`                   | `dim_med_device_associations`             |
| device_associations     | `dim_med_device_associations_context_identifier_type_coding`     | `dim_med_device_associations`             |
| device_associations     | `dim_med_device_associations_device_identifier_type_coding`      | `dim_med_device_associations`             |
| device_associations     | `dim_med_device_associations_recorder_identifier_type_coding`    | `dim_med_device_associations`             |
| device_associations     | `dim_med_device_associations_recorder_legal_entity_identifier_t` | `dim_med_device_associations`             |
| device_associations     | `dim_med_device_associations_report_origin_coding`               | `dim_med_device_associations`             |
| device_associations     | `dim_med_device_associations_status_reason_coding`               | `dim_med_device_associations`             |
| detected_issues         | `dim_med_detected_issues`                                        | головна таблиця                           |
| detected_issues         | `dim_med_detected_issues_author_identifier_type_coding`          | `dim_med_detected_issues`                 |
| detected_issues         | `dim_med_detected_issues_code_coding`                            | `dim_med_detected_issues`                 |
| detected_issues         | `dim_med_detected_issues_encounter_identifier_type_coding`       | `dim_med_detected_issues`                 |
| detected_issues         | `dim_med_detected_issues_implicated_identifier_type_coding`      | `dim_med_detected_issues`                 |
| detected_issues         | `dim_med_detected_issues_recorder_identifier_type_coding`        | `dim_med_detected_issues`                 |
| detected_issues         | `dim_med_detected_issues_recorder_legal_entity_identifier_type_` | `dim_med_detected_issues`                 |
| detected_issues         | `dim_med_detected_issues_status_reason_coding`                   | `dim_med_detected_issues`                 |
| detected_issues         | `dim_med_detected_issues_subject_identifier_type_coding`         | `dim_med_detected_issues`                 |
| procedures_focal_device | `dim_med_procedures_focal_device`                                | таблиця процедур (немає у вибірці)        |
| procedures_focal_device | `dim_med_procedures_focal_device_action_coding`                  | `dim_med_procedures_focal_device`         |
| procedures_focal_device | `dim_med_procedures_focal_device_manipulated_identifier_type_co` | `dim_med_procedures_focal_device`         |
| device_requests         | `dim_med_device_requests`                                        | головна таблиця                           |
| device_requests         | `dim_med_device_requests_based_on`                               | `dim_med_device_requests`                 |
| device_requests         | `dim_med_device_requests_based_on_identifier_type_coding`        | `dim_med_device_requests_based_on`        |
| device_requests         | `dim_med_device_requests_code_coding`                            | `dim_med_device_requests`                 |
| device_requests         | `dim_med_device_requests_code_reference_identifier_type_coding`  | `dim_med_device_requests`                 |
| device_requests         | `dim_med_device_requests_encounter_identifier_type_coding`       | `dim_med_device_requests`                 |
| device_requests         | `dim_med_device_requests_parameter`                              | `dim_med_device_requests`                 |
| device_requests         | `dim_med_device_requests_parameter_code_coding`                  | `dim_med_device_requests_parameter`       |
| device_requests         | `dim_med_device_requests_parameter_value_codeable_concept_codin` | `dim_med_device_requests_parameter`       |
| device_requests         | `dim_med_device_requests_performer_identifier_type_coding`       | `dim_med_device_requests`                 |
| device_requests         | `dim_med_device_requests_program_identifier_type_coding`         | `dim_med_device_requests`                 |
| device_requests         | `dim_med_device_requests_reason`                                 | `dim_med_device_requests`                 |
| device_requests         | `dim_med_device_requests_reason_identifier_type_coding`          | `dim_med_device_requests_reason`          |
| device_requests         | `dim_med_device_requests_requester_identifier_type_coding`       | `dim_med_device_requests`                 |
| device_requests         | `dim_med_device_requests_requester_legal_entity_identifier_type` | `dim_med_device_requests`                 |
| device_requests         | `dim_med_device_requests_signed_content_links`                   | `dim_med_device_requests`                 |
| device_requests         | `dim_med_device_requests_status_reason_coding`                   | `dim_med_device_requests`                 |
| device_requests         | `dim_med_device_requests_supporting_info`                        | `dim_med_device_requests`                 |
| device_requests         | `dim_med_device_requests_supporting_info_identifier_type_coding` | `dim_med_device_requests_supporting_info` |
| device_dispenses        | `dim_med_device_dispenses`                                       | головна таблиця                           |
| device_dispenses        | `dim_med_device_dispenses_based_on_identifier_type_coding`       | `dim_med_device_dispenses`                |
| device_dispenses        | `dim_med_device_dispenses_details`                               | `dim_med_device_dispenses`                |
| device_dispenses        | `dim_med_device_dispenses_details_device_identifier_type_coding` | `dim_med_device_dispenses_details`        |
| device_dispenses        | `dim_med_device_dispenses_details_program_device_identifier_typ` | `dim_med_device_dispenses_details`        |
| device_dispenses        | `dim_med_device_dispenses_location_identifier_type_coding`       | `dim_med_device_dispenses`                |
| device_dispenses        | `dim_med_device_dispenses_performer_identifier_type_coding`      | `dim_med_device_dispenses`                |
| device_dispenses        | `dim_med_device_dispenses_performer_legal_entity_identifier_typ` | `dim_med_device_dispenses`                |
| device_dispenses        | `dim_med_device_dispenses_program_identifier_type_coding`        | `dim_med_device_dispenses`                |
| device_dispenses        | `dim_med_device_dispenses_signed_content_links`                  | `dim_med_device_dispenses`                |
