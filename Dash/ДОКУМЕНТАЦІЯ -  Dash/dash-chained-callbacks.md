---
tags:
  - youtube
  - dash
  - plotly
---

# Ланцюгові колбеки (Chained Callbacks) у Dash
---

🔗 [YouTube](https://youtu.be/0DJgyiHUih0?si=7fjJAC_7c9C6uS4b)
(3:40)

**Ланцюгові колбеки (chained callbacks)** — це архітектурний патерн у Dash, за якого результат виконання (`Output`) одного колбеку стає вхідним параметром (`Input`) для іншого, викликаючи їх послідовне спрацьовування.

Цей підхід використовується для побудови багатокрокових форм або залежних списків, коли вибір у першому полі (наприклад, країни) визначає варіанти у другому полі (наприклад, міст).

---

##  Основні принципи та кроки побудови ланцюгових колбеків
[[dash-chained-callbacks]]

1. **Динамічне оновлення доступних варіантів**:
   - **Принцип:** Перший колбек реагує на зміну вибору першого елемента (`Input`) і оновлює список доступних опцій (`Output` → `options`) для другого елемента.

2. **Автоматичне обрання значення за замовчуванням**:
   - **Принцип:** Другий колбек відстежує оновлення доступних опцій другого елемента (`Input` → `options`) і автоматично вибирає перше значення (`Output` → `value`), запобігаючи появі порожніх або некоректних полів у користувача.

3. **Обробка підсумкового стану**:
   - **Принцип:** Третій колбек отримує поточні значення обох елементів як вхідні параметри (`Inputs`) та виводить кінцевий результат чи графік (`Output` → `children` / `figure`).

4. **Автоматичний контроль послідовності (Safety Net)**:
   - **Принцип:** Dash самостійно керує часом виконання: при зміні першого компонента система призупиняє фінальний колбек і чекає на завершення проміжного оновлення міст. Це гарантує захист від відображення некоректного стану (наприклад, комбінації «США» та «Монреаль»).

---

## 💻 Приклад реалізації ланцюгових колбеків у Dash

```python
import dash
from dash import dcc, html, Input, Output

# Словник із залежними даними
all_options = {
    'USA': ['New York City', 'San Francisco', 'Cincinnati'],
    'Canada': ['Montreal', 'Toronto', 'Ottawa']
}

app = dash.Dash(__name__)

app.layout = html.Div([
    dcc.RadioItems(
        id='countries-radio',
        options=[{'label': k, 'value': k} for k in all_options.keys()],
        value='USA'
    ),
    html.Hr(),
    dcc.RadioItems(id='cities-radio'),
    html.Hr(),
    html.Div(id='display-selected-values')
])

# 1. Перший колбек: Оновлює варіанти міст залежно від обраної країни
@app.callback(
    Output('cities-radio', 'options'),
    Input('countries-radio', 'value')
)
def set_cities_options(selected_country):
    return [{'label': i, 'value': i} for i in all_options[selected_country]]

# 2. Другий колбек: Автоматично вибирає перше місто після оновлення опцій
@app.callback(
    Output('cities-radio', 'value'),
    Input('cities-radio', 'options')
)
def set_cities_value(available_options):
    return available_options[0]['value']

# 3. Третій колбек: Виводить кінцевий текстовий результат
@app.callback(
    Output('display-selected-values', 'children'),
    Input('countries-radio', 'value'),
    Input('cities-radio', 'value')
)
def set_display_children(selected_country, selected_city):
    return f'{selected_city} є містом у країні {selected_country}.'
```


Схема взаємодії елементів [[chaine_callback.pdf]]

