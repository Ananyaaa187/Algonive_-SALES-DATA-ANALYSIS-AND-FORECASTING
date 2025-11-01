import pandas as pd
from dash import Dash, dcc, html, Input, Output
import plotly.express as px

# Load your dataset
data = pd.read_csv(r"C:\Projects\task-2\sales.csv")

# Initialize the app
app = Dash(__name__)

# App layout
app.layout = html.Div([
    html.H1("📊 Sales Data Analysis & Forecasting Dashboard", style={'textAlign': 'center'}),
    html.P("Analyze past sales trends and predict future revenue.", style={'textAlign': 'center'}),

    # Dropdown filter for Region
    html.Label("Select Region:", style={'fontWeight': 'bold', 'marginTop': '20px'}),
    dcc.Dropdown(
        id='region-filter',
        options=[{'label': region, 'value': region} for region in data['Region'].unique()],
        value=data['Region'].unique()[0],
        style={'width': '50%', 'margin': 'auto'}
    ),

    # Line chart
    html.Div([
        dcc.Graph(id='sales-trend')
    ], style={'padding': '20px'})
])

# Callback: update graph when region changes
@app.callback(
    Output('sales-trend', 'figure'),
    Input('region-filter', 'value')
)
def update_graph(selected_region):
    filtered = data[data['Region'] == selected_region]
    fig = px.line(
        filtered,
        x='Date',
        y='Sales',
        title=f"Sales Trend for {selected_region} Region",
        markers=True
    )
    fig.update_layout(title_x=0.5)
    return fig

# Run the app
if __name__ == "__main__":
    app.run(debug=True)
