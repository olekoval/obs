# Передача стану та зберігання даних через `dcc.Store` у Dash

Компонент **`dcc.Store`** призначений для безпечного збереження даних у веббраузері користувача та їх передачі між різними callback-функціями. Це дозволяє реалізувати безстатусну (stateless) архітектуру Dash, виконувати важкі обчислення або фільтрацію лише один раз і повторно використовувати проміжні результати без змінення глобальних змінних.

---

## 📦 Типи сховищ (`storage_type`)

Параметр `storage_type` у `dcc.Store` визначає тривалість життя та місце збереження даних:

1. **`memory`** *(за замовчуванням)*:
   - **Де зберігається:** Тільки в оперативній пам'яті браузера.
   - **Поведінка:** Дані скидаються до початкового стану при кожному оновленні сторінки (F5).

2. **`session`**:
   - **Де зберігається:** У `window.sessionStorage` браузера.
   - **Поведінка:** Дані зберігаються під час оновлення сторінки, але автоматично видаляються після закриття відповідної вкладки чи браузера.

3. **`local`**:
   - **Де зберігається:** У `window.localStorage` браузера.
   - **Поведінка:** Дані зберігаються довготривало і залишаються доступними навіть після повного закриття та повторного відкриття браузера.

---

## 💡 Основні принципи та обмеження

- **Серіалізація даних у JSON**: `dcc.Store` зберігає дані у форматі JSON (словники, списки, типи Python або серіалізовані датафрейми Pandas через `.to_dict('records')` або `.to_json()`).
- **Спільний проміжний результат (Intermediate Value)**: Замість повторення важких обчислень у кількох колбеках, перший колбек зберігає результат у `Output('store-id', 'data')`, а інші зчитують його як `Input('store-id', 'data')`.
- **Обмеження за обсягом сховища**: Обсяг даних обмежений ємністю браузерного сховища (зазвичай від 2 МБ до 10 МБ). Для масивних датасетів рекомендується здійснювати попереднє фільтрування чи агрегацію на боці сервера.

---

## 💻 Приклад збереження та передачі даних через `dcc.Store`

У наведеному прикладі один callback обробляє вхідні дані та зберігає відфільтрований результат у `dcc.Store`, а два інші паралельно зчитують ці дані для оновлення таблиці та побудови графіка:

```python
from dash import Dash, html, dcc, Input, Output, callback, no_update
import dash_ag_grid as dag
import plotly.express as px
import pandas as pd

app = Dash(__name__)

# Завантаження даних на початку скрипту
df = pd.read_csv('https://raw.githubusercontent.com/plotly/datasets/master/gapminderDataFiveYear.csv')

app.layout = html.Div([
    # Сховище у пам'яті браузера для зберігання проміжних даних
    dcc.Store(id='memory-output'),
    
    dcc.Dropdown(
        df.country.unique(),
        ['Canada', 'United States'],
        multi=True,
        id='memory-countries'
    ),
    dcc.Dropdown(
        {'lifeExp': 'Life expectancy', 'gdpPercap': 'GDP per capita'},
        'lifeExp',
        id='memory-field'
    ),
    dcc.Graph(id='memory-graph'),
    dag.AgGrid(
        id='memory-table',
        columnDefs=[{'field': i} for i in df.columns],
        dashGridOptions={"pagination": True}
    )
])

# 1. КОЛБЕК ОБРОБКИ: Записує відфільтровані дані в dcc.Store
@callback(
    Output('memory-output', 'data'),
    Input('memory-countries', 'value')
)
def filter_countries(countries_selected):
    if not countries_selected:
        return df.to_dict('records')
    dff = df[df['country'].isin(countries_selected)]
    return dff.to_dict('records')

# 2. КОЛБЕК ТАБЛИЦІ: Читає дані з dcc.Store як Input
@callback(
    Output('memory-table', 'rowData'),
    Input('memory-output', 'data')
)
def update_table(data):
    if data is None:
        return no_update
    return data

# 3. КОЛБЕК ГРАФІКА: Читає дані з dcc.Store та будує графік
@callback(
    Output('memory-graph', 'figure'),
    Input('memory-output', 'data'),
    Input('memory-field', 'value')
)
def update_graph(data, field):
    if data is None:
        return no_update
    dff = pd.DataFrame(data)
    fig = px.line(
        dff,
        x='year',
        y=field,
        color='country',
        markers=True,
        title=f'{field} over time'
    )
    return fig

if __name__ == '__main__':
    app.run(debug=True)
```
