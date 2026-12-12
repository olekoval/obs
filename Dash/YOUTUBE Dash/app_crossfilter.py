import dash
from dash import dcc, html, Input, Output
import plotly.express as px
import pandas as pd

app = dash.Dash(__name__)

df = pd.read_csv('https://raw.githubusercontent.com/plotly/datasets/master/gapminderDataFiveYear.csv')

available_indicators = ['lifeExp', 'gdpPercap', 'pop']

app.layout = html.Div([
    html.Div([
        # Left Panel: Scatter Plot Controls & Main Graph
        html.Div([
            html.Div([
                dcc.Dropdown(
                    id='crossfilter-xaxis-column',
                    options=[{'label': i, 'value': i} for i in available_indicators],
                    value='gdpPercap'
                ),
                dcc.RadioItems(
                    id='crossfilter-xaxis-type',
                    options=[{'label': i, 'value': i} for i in ['Linear', 'Log']],
                    value='Log',
                    inline=True
                )
            ], style={'width': '49%', 'display': 'inline-block'}),

            html.Div([
                dcc.Dropdown(
                    id='crossfilter-yaxis-column',
                    options=[{'label': i, 'value': i} for i in available_indicators],
                    value='lifeExp'
                ),
                dcc.RadioItems(
                    id='crossfilter-yaxis-type',
                    options=[{'label': i, 'value': i} for i in ['Linear', 'Log']],
                    value='Linear',
                    inline=True
                )
            ], style={'width': '49%', 'float': 'right', 'display': 'inline-block'}),

            dcc.Graph(
                id='crossfilter-indicator-scatter',
                # Initial hoverData set to Japan to prevent error on initial load
                hoverData={'points': [{'customdata': 'Japan'}]}
            ),

            dcc.Slider(
                id='crossfilter-year--slider',
                min=df['year'].min(),
                max=df['year'].max(),
                step=None,
                value=df['year'].max(),
                marks={str(year): str(year) for year in df['year'].unique()}
            )
        ], style={'width': '49%', 'display': 'inline-block', 'padding': '10px'}),

        # Right Panel: Two Time Series Line Charts
        html.Div([
            dcc.Graph(id='x-time-series'),
            dcc.Graph(id='y-time-series'),
        ], style={'width': '48%', 'display': 'inline-block', 'float': 'right', 'padding': '10px'})
    ])
])

def create_time_series(dff, axis_type, title):
    fig = px.scatter(dff, x='year', y='value')
    fig.update_traces(mode='lines+markers')
    fig.update_xaxes(showgrid=True)
    fig.update_yaxes(type='linear' if axis_type == 'Linear' else 'log')
    fig.add_annotation(
        x=0, y=0.85, xanchor='left', yanchor='bottom',
        xref='paper', yref='paper', showarrow=False, align='left',
        text=title
    )
    fig.update_layout(height=225, margin={'l': 20, 'b': 30, 'r': 10, 't': 10})
    return fig

@app.callback(
    Output('crossfilter-indicator-scatter', 'figure'),
    Input('crossfilter-xaxis-column', 'value'),
    Input('crossfilter-yaxis-column', 'value'),
    Input('crossfilter-xaxis-type', 'value'),
    Input('crossfilter-yaxis-type', 'value'),
    Input('crossfilter-year--slider', 'value')
)
def update_graph(xaxis_column_name, yaxis_column_name, xaxis_type, yaxis_type, year_value):
    dff = df[df['year'] == year_value]
    fig = px.scatter(
        x=dff[xaxis_column_name],
        y=dff[yaxis_column_name],
        hover_name=dff['country']
    )
    fig.update_traces(customdata=dff['country'])
    fig.update_xaxes(title=xaxis_column_name, type='linear' if xaxis_type == 'Linear' else 'log')
    fig.update_yaxes(title=yaxis_column_name, type='linear' if yaxis_type == 'Linear' else 'log')
    fig.update_layout(margin={'l': 40, 'b': 40, 't': 10, 'r': 0}, hovermode='closest')
    return fig

@app.callback(
    Output('x-time-series', 'figure'),
    Input('crossfilter-indicator-scatter', 'hoverData'),
    Input('crossfilter-xaxis-column', 'value'),
    Input('crossfilter-xaxis-type', 'value')
)
def update_x_timeseries(hoverData, xaxis_column_name, axis_type):
    country_name = hoverData['points'][0]['customdata']
    dff = df[df['country'] == country_name]
    dff = dff[['year', xaxis_column_name]].rename(columns={xaxis_column_name: 'value'})
    title = f"<b>{country_name}</b><br>{xaxis_column_name}"
    return create_time_series(dff, axis_type, title)

@app.callback(
    Output('y-time-series', 'figure'),
    Input('crossfilter-indicator-scatter', 'hoverData'),
    Input('crossfilter-yaxis-column', 'value'),
    Input('crossfilter-yaxis-type', 'value')
)
def update_y_timeseries(hoverData, yaxis_column_name, axis_type):
    country_name = hoverData['points'][0]['customdata']
    dff = df[df['country'] == country_name]
    dff = dff[['year', yaxis_column_name]].rename(columns={yaxis_column_name: 'value'})
    title = f"<b>{country_name}</b><br>{yaxis_column_name}"
    return create_time_series(dff, axis_type, title)

if __name__ == '__main__':
    app.run(debug=True)
