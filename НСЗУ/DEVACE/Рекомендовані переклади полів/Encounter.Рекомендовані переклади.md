# Encounter\.Рекомендовані переклади

|  |
| --- |
| ** Останні зміни** |
| **Обов'язковий параметр/об'єкт** |

|  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Attribute Name** | **Sub Attribute Name** | **Attribute Type** | **Переклад (рекомендований)** | **Реалізація МІС 01.04 обов'язкова** | **Заповнює користувач** | **Відтворення в UI** | **Нотатки** | [**метод API **](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/encounter-data-package/dummy-encounter-package) [**Submit Encounter **](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/encounter-data-package/dummy-encounter-package) [**Package**](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/encounter-data-package/dummy-encounter-package) | [**метод API **](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/encounter-data-package/cancel-encounter-package-dummy) [**Cancel Encounter **](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/encounter-data-package/cancel-encounter-package-dummy) [**Package**](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/encounter-data-package/cancel-encounter-package-dummy) | [**метод API **](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/encounter/get-encounter-by-id) [**Get Encounter **](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/encounter/get-encounter-by-id) [**by ID**](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/encounter/get-encounter-by-id) |
| id |  |  | ідентифікатор запису | так | ні | так |  | так | так | так |
| status |  |  | статус взаємодії | так | ні | так |  | так | так | так |
| date |  |  | дата взаємодії | так | ні | так |  | так | так | так |
| incoming\_referral |  | object | посилання на направлення | так | так/ні | так | посилання на вхідне ЕН | так | так | так |
| incoming\_referral | identifier | object | ідентифікатор направлення | так | так/ні | так |  | так | так | так |
| paper\_referral |  | object | посилання на паперове направлення | ні | так | так |  | так | так | так |
| paper\_referral | requisition |  | номер направлення | ні | так | так |  | так | так | так |
| paper\_referral | requester\_legal\_entity\_name |  | найменування НМП | ні | так | так |  | так | так | так |
| paper\_referral | requester\_legal\_entity\_edrpou |  | ЄДРПОУ НМП | ні | так | так |  | так | так | так |
| paper\_referral | requester\_employee\_name |  | автор направлення | ні | так | так |  | так | так | так |
| paper\_referral | service\_request\_date |  | дата направлення | ні | так | так |  | так | так | так |
| paper\_referral | note |  | нотатки | ні | так | так |  | так | так | так |
| visit |  | object | візит | так | ні | ні |  | так | так | так |
| episode |  | object | епізод МД | так | ні | так |  | так | так | так |
| class |  | object | клас взаємодії | так | ні | так |  | так | так | так |
| type |  | object | тип взаємодії | так | так | так |  | так | так | так |
| priority |  | object | приорітет | так | так | так |  | так | так | так |
| performer |  | object | виконавець | так | ні | так |  | так | так | так |
| reasons |  |  | причини звернення | так | так | так | причина в ICPC2 | так | так | так |
| diagnoses |  |  | інформація про діагнози | так | так | так | МКХ-10 АМ | так | так | так |
| diagnoses | condition | object | стан | так | так | так | можливі стани: основний (“primary”), супутній (“comorbidity”), ускладнення (“complication”) | так | так | так |
| diagnoses | code | object | діагноз | так | так | так | використання користувачем МКХ-10 (СМД) або ICPC2 (ПМД) коду | так | ні | так |
| diagnoses | role | object | роль діагнозу | так | так | так |  | так | так | так |
| diagnoses | rank |  | значимість діагнозу | ні | ні | ні |  | так | так | так |
| actions |  |  | дії лікаря | так | так | так | Виводити тільки для лікарів ПМД | так | так | так |
| action\_references |  | object | послуги | так | так | так | Виводити тільки для лікарів СМД. Заповнюються коди консультацій та процедур, якщо сутність Procedure не реалізована в МІС. ACHI | так | так | так |
| division |  | object | місце надання послуги | так | ні | так |  | так | так | так |
| prescriptions |  |  | призначення лікаря | так | так | так |  | так | так | так |
| supporting\_info |  | array of objects | додаткова інформація | так | так | так |  | так | так | так |
| hospitalization |  | object | блок даних по госпіталізації | так | так | так |  | так | так | так |
| hospitalization | admit\_source | object | підстава звернення | так | так | так |  | так | так | так |
| hospitalization | re\_admission | object | ознака повторної госпіталізації | так | так | так |  | так | так | так |
| hospitalization | destination | object | заклад, у який переведено пацієнта | так | так | так |  | так | так | так |
| hospitalization | discharge\_disposition | object | результат лікування | так | так | так |  | так | так | так |
| hospitalization | discharge\_department | object | департамент виписки | ні | так | так |  | так | так | так |
| hospitalization | pre\_admission\_identifier |  | номер виклику швидкої допомоги | так | так | так |  | так | так | так |
| explanatory\_letter |  |  | обґрунтування підстав визначення помилкового внесення медичної документації | так | так | так |  | ні | так | так |
| cancellation\_reason |  | object | причина позначення як введений помилково | так | так | так |  | ні | так | так |
