import sqlite3
import pandas as pd
import dash
from dash import html, dcc,dash_table
from householddata import query
import plotly.express as px

# Connect to the SQLite database
conn = sqlite3.connect('Household.db')
cursor = conn.cursor()
  
# Execute the query
cursor.execute(query)

# Fetch all rows
rows = cursor.fetchall()

# Load the data into a pandas DataFrame with column names
columns = [description[0] for description in cursor.description]  # Get column names
data = pd.DataFrame(rows, columns=columns)
data.columns = data.columns.str.lower()
df = data  # now with lowercase columns
# Round strata_weight column
df['strata_weight'] = df['strata_weight'].round(2)

print(df.columns)

# Close the connection
cursor.close()
conn.close()

# --- AGGREGATION STEP FOR BAR CHART ---
df_bar = df.groupby(['city', 'sex'], as_index=False)['strata_weight'].sum()

df_line = df[df['city'] == 'Auckland'].groupby('individual_id', as_index=False)['strata_weight'].mean()

df_multi_bar = df.groupby(['city', 'education'], as_index=False)['strata_weight'].sum()


# Initialize the Dash app
app = dash.Dash(__name__)

# Data Table with styling
table = dash_table.DataTable(
    columns=[{'name': i, 'id': i} for i in df.columns],
    data=df.to_dict('records'),
    style_table={'overflowX': 'auto', 'margin': 'auto', 'maxWidth': '100%'},
    page_size=10,
    style_header={
        'backgroundColor': '#0074D9',
        'color': 'white',
        'fontWeight': 'bold',
        'border': '1px solid black'
    },
    style_cell={
        'textAlign': 'center',
        'minWidth': '80px',
        'maxWidth': '150px',
        'whiteSpace': 'normal',
        'fontFamily': 'Arial, sans-serif',
        'fontSize': '10px',
        'padding': '2px'
    },
    style_data={'border': '1px solid grey'}
)

# Bar chart: Average strata_weight by city and gender

bar_fig = px.bar(
    df_bar, 
    x='city', 
    y='strata_weight', 
    color='sex',
    barmode='group',
    title='Strata Weight by City and Gender',
    text_auto=True,
    color_discrete_sequence=['#63b9fa', '#ef893b'],
    labels={'strata_weight':'Strata Weight', 'city':'City', 'sex':'sex'},
    template='plotly_white',
    width=500,
    height=500
)

bar_fig.update_layout(
    title_font=dict(size=20, color='darkblue'),
    xaxis_title='City',
    yaxis_title='Strata Weight',
    legend=dict(orientation='h', y=1.02, x=1, xanchor='right', bgcolor='rgba(255,255,255,0)'),
    bargap=0.2,
    bargroupgap=0.1,
    plot_bgcolor='white'
)

# Histogram: Age distribution

hist_fig = px.histogram(
    df, 
    x='age_in_years',            # X-axis variable
    nbins=10,                    # Number of bins
    title="Age Distribution",     # Main title
    color_discrete_sequence=['#00CC96'],  # Custom bar color
    opacity=0.8,                 # Bar transparency
    labels={'age_in_years':'Age (Years)', 'count':'Number of Individuals'},
    template='plotly_white',     # Clean and modern background
    width=600, 
    height=450,
    text_auto=True               # Show frequency/count values on bars (Plotly>=5.5)
)

# Further layout customization
hist_fig.update_layout(
    title_font=dict(size=22, color='darkgreen'),
    xaxis_title='Age (Years)',
    yaxis_title='Frequency',
    bargap=0.1,                   # Gap between bars
    plot_bgcolor='white'
)

# Optional: style bar edges for better readability
hist_fig.update_traces(
    marker_line_color='black',
    marker_line_width=1.2
)

# Line graph

line_fig = px.line(
    df_line,
    x='individual_id',
    y='strata_weight',
    title="Strata Weight by Individual ID (Auckland)",
    markers=True
)

line_fig.update_layout(
    title_font=dict(size=20, color='#1f77b4'),
    xaxis_title='Individual ID',
    yaxis_title='Strata Weight',
    plot_bgcolor='white',
    width=500,
    height=350,
    xaxis_tickangle=0,
    margin=dict(l=60, r=20, t=60, b=40),
    showlegend=False
)

line_fig.update_traces(
    line=dict(color='#636EFA', width=3),
    marker=dict(symbol='circle', size=7, color='#EF553B')
)


# Multiple Bar Chart: strata_weight by city and education


multi_bar_fig = px.bar(
    df_multi_bar,
    x='city',
    y='strata_weight',
    color='education',
    barmode='group',
    title="Strata Weight by City and Education",
    text_auto=True,
    color_discrete_sequence=['#636EFA', '#EF553B', '#00CC96', '#AB63FA'], # custom color palette
    labels={'strata_weight': 'Strata Weight', 'city': 'City', 'education': 'Education'},
    template='plotly_white',
    width=800,
    height=500
)  

multi_bar_fig.update_layout(
    title_font=dict(size=24, color='darkblue'),
    legend=dict(title='Education', orientation='h', y=1.02, x=1, xanchor='right', bgcolor='rgba(255,255,255,0)'),
    xaxis_title='City',
    yaxis_title='Strata Weight',
    bargap=0.15,          # Set gap between bars
    bargroupgap=0.05,     # Gap between groups
    plot_bgcolor='white'
)
multi_bar_fig.update_traces(
    marker_line_color='black',
    marker_line_width=1.2
)


# Dashboard layout
app.layout = html.Div([
    html.H1('My Dashboard'),
    html.H2('Result Table'),
    table,
    html.H2('Bar Chart'),
    dcc.Graph(figure=bar_fig),
    html.H2('Histogram'),
    dcc.Graph(figure=hist_fig),
    html.H2('Line Graph'),
    dcc.Graph(figure=line_fig),
    html.H2('Multiple Bar Chart'),
    dcc.Graph(figure=multi_bar_fig),
], style={'margin': 30})


# Run the app
if __name__ == '__main__':
    app.run(debug=True)
