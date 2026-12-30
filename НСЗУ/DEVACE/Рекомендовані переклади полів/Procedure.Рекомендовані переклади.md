# Procedure\.Рекомендовані переклади



|  |  |  |  |  |  |  |  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| **Attribute Name** | **Sub Attribute Name** | **Attribute Type** | **Переклад (рекомендований)** | **Реалізація МІС 01.04 обов'язкова** | **Заповнює користувач** | **Відтворення в UI** | **Нотатки** | [**метод API **](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/encounter-data-package/dummy-encounter-package) [**Submit Encounter **](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/encounter-data-package/dummy-encounter-package) [**Package**](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/encounter-data-package/dummy-encounter-package) | [**метод API **](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/procedures/dummy-create-procedure) [**Create Procedure**](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/procedures/dummy-create-procedure) | [**метод API **](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/procedures/get-procedures-by-id) [**Get Procedures**](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/procedures/get-procedures-by-id) [**By ID**](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/procedures/get-procedures-by-id) | [**метод API **](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/procedures/get-procedures-by-search-params) [**Get Procedures**](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/procedures/get-procedures-by-search-params) [**By Search Params**](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/procedures/get-procedures-by-search-params) | [**метод API **](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/procedures/dummy-cancel-procedure) [**Cancel **](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/procedures/dummy-cancel-procedure) [**Procedure**](https://ehealthmedicaleventsapi.docs.apiary.io/#reference/medical-events/procedures/dummy-cancel-procedure) |
| id |  |  | ідентифікатор запису | так | ні | так |  | так | так | так | так | так |
| based\_on |  |  | посилання на направлення | так | так | так |  | так | так | так | так | так |
| paper\_referral |  | object | посилання на паперове направлення | ні | так | так |  | так | так | так | так | так |
| paper\_referral | requisition |  | номер направлення | ні | так | так |  | так | так | так | так | так |
| paper\_referral | requester\_legal\_entity\_name |  | найменування НМП | ні | так | так |  | так | так | так | так | так |
| paper\_referral | requester\_legal\_entity\_edrpou |  | ЄДРПОУ НМП | ні | так | так |  | так | так | так | так | так |
| paper\_referral | requester\_employee\_name |  | автор направлення | ні | так | так |  | так | так | так | так | так |
| paper\_referral | service\_request\_date |  | дата направлення | ні | так | так |  | так | так | так | так | так |
| paper\_referral | note |  | нотатки | ні | так | так |  | так | так | так | так | так |
| status |  |  | статус процедури | так | ні | так |  | так | так | так | так | так |
| status\_reason |  | object | пояснення до статусу | так | ні | так |  | так | так | так | так | так |
| code |  | object | код послуги за процедурою | так | так | так |  | так | так | так | так | так |
| encounter |  | object | посилання на взаємодію | так | ні | так |  | так | ні | так | так | ні |
| performed\_date\_time |  |  | дата та час | так | так/ні | так | дата та час проведення процедури | так | так | так | так | так |
| recorded\_by |  | object | ким подано до Системи | так | так/ні | так |  | так | так | так | так | так |
| primary\_source |  |  | ознака первинного джерела даних (так/ні) | так | так | так |  | так | так | так | так | так |
| performer |  |  | виконавець процедури | так | так | так | заповнюється, якщо primary\_source = True. Зазначається ПІБ та ID співробітника закладу, відповідального за виконання процедури. | так | так | так | так | так |
| report\_origin |  | object | посилання на джерело | так | так/ні | так/ні | заповнюється, якщо primary\_source = False. Вказується джерело історичної інформації (зі слів пацієнта, з паперового носія, тощо) | так | так | так | так | так |
| division |  | object | місце надання послуги | так | так/ні | так |  | так | так | так | так | так |
| managing\_organization |  | object | ідентифікатор НМП | так | ні | так |  | так | так | так | так | так |
| reason\_reference |  | array | посилання на причину | так | ні | так |  | так | так | так | так | так |
| outcome |  | object | результат проведення процедури | так | так | так |  | так | так | так | так | так |
| complication\_details |  | array | ускладнення | ні | ні | ні | ускладнення, які виникли під час процедури або в найближчий період після виконання. Може бути заповнено лише для процедури в пакеті взаємодії та лише з посиланням на цю взаємодію | так | ні | так | так | ні |
| note |  |  | нотатки | так | так | так |  | так | так | так | так | так |
| category |  | object | категорія процедури | так | так | так |  | так | так | так | так | так |
| explanatory\_letter |  |  | обґрунтування підстав визначення помилкового внесення медичної документації | так | так/ні | так |  | ні | ні | так | так | так |
| origin\_episode |  | object | посилання на оригінальний епізод | так | ні | так | автоматично встановлюється Системою як ідентифікатор Епізоду МД, на підставі якого було створено ЕН | ні | ні | так | так | ні |
| performed\_period |   | period | Період проведення процедури |   | так | так |   | так | так | так | так | так |
| performed\_period | start |   | Початок періоду |   | так | так |   | так | так | так | так | так |
| performed\_period | end |   | Кінець періоду |   | так | так |   | так | так | так | так | так |
| used\_codes | code | array of objects | Проведено з використанням |   | так | так |   | так | так | так | так | ні |
