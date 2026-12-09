---
tags:
  - dash
  - plotly
url: https://www.youtube.com/watch?v=ZTygpg6ZnNc
---

---

 [[YouTube - Dash]]

**Властивості dcc.Graph які запускають @callback()**

![[Pasted image 20261209064850.png]]

## app_interactions.py
ВАЖЛИВО у fig передати аргумент custom_data
```python
fig = px.scatter(
    df, x="x", y="y", text="city",
    hover_name="city",
    custom_data=["customdata", "city"] # !!!
)
```
Основний скрипт:
```python
import json
import dash
from dash import dcc, html, Input, Output
import plotly.express as px
import pandas as pd

app = dash.Dash(__name__)

# Diagnostic dataset
df = pd.DataFrame({
    "x": [1, 2, 1.5, 3, 2.5, 4, 3.5],
    "y": [10, 11, 12, 13, 14, 15, 16],
    "customdata": ["Alpha", "Beta", "Gamma", "Delta", "Epsilon", "Zeta", "Eta"],
    "city": ["New York", "London", "Paris", "Tokyo", "Berlin", "Sydney", "Toronto"]
})

# Scatter plot with customdata and clickmode
fig = px.scatter(
    df, x="x", y="y", text="city",
    hover_name="city",
    custom_data=["customdata", "city"]
)
fig.update_layout(clickmode='event+select')
fig.update_traces(marker_size=12)

app.layout = html.Div([
    html.H2("Dash Graph Interaction Properties Diagnostic Tool"),
    dcc.Graph(
        id='basic-interactions',
        figure=fig
    ),
    html.Div([
        html.Div([
            dcc.Markdown("**Hover Data**"),
            html.Pre(id='hover-data', style={'border': '1px solid #ccc', 'padding': '10px', 'overflowX': 'scroll'})
        ], style={'width': '24%', 'display': 'inline-block', 'verticalAlign': 'top'}),
        
        html.Div([
            dcc.Markdown("**Click Data**"),
            html.Pre(id='click-data', style={'border': '1px solid #ccc', 'padding': '10px', 'overflowX': 'scroll'})
        ], style={'width': '24%', 'display': 'inline-block', 'verticalAlign': 'top', 'marginLeft': '1%'}),
        
        html.Div([
            dcc.Markdown("**Selection Data**"),
            html.Pre(id='selected-data', style={'border': '1px solid #ccc', 'padding': '10px', 'overflowX': 'scroll'})
        ], style={'width': '24%', 'display': 'inline-block', 'verticalAlign': 'top', 'marginLeft': '1%'}),
        
        html.Div([
            dcc.Markdown("**Relayout Data**"),
            html.Pre(id='relayout-data', style={'border': '1px solid #ccc', 'padding': '10px', 'overflowX': 'scroll'})
        ], style={'width': '24%', 'display': 'inline-block', 'verticalAlign': 'top', 'marginLeft': '1%'})
    ])
])

@app.callback(
    Output('hover-data', 'children'),
    Input('basic-interactions', 'hoverData')
)
def display_hover_data(hoverData):
    return json.dumps(hoverData, indent=2)

@app.callback(
    Output('click-data', 'children'),
    Input('basic-interactions', 'clickData')
)
def display_click_data(clickData):
    return json.dumps(clickData, indent=2)

@app.callback(
    Output('selected-data', 'children'),
    Input('basic-interactions', 'selectedData')
)
def display_selected_data(selectedData):
    return json.dumps(selectedData, indent=2)

@app.callback(
    Output('relayout-data', 'children'),
    Input('basic-interactions', 'relayoutData')
)
def display_relayout_data(relayoutData):
    return json.dumps(relayoutData, indent=2)

if __name__ == '__main__':
    app.run(debug=True)

```
