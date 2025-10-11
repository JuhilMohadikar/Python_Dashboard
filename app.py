import pandas as pd
from dash import Dash, dash_table, html

# Load all Excel files into DataFrames
df_master = pd.read_excel(r'C:\Users\lenovo\Desktop\Data_science\Data\xlsx data\HouseHoldmasterdetail.xlsx')
df_individual = pd.read_excel(r'C:\Users\lenovo\Desktop\Data_science\Data\xlsx data\HouseholIndividualDetails.xlsx')
df_day1 = pd.read_excel(r'C:\Users\lenovo\Desktop\Data_science\Data\xlsx data\Viewership data day1.xlsx')
df_day2 = pd.read_excel(r'C:\Users\lenovo\Desktop\Data_science\Data\xlsx data\Viewership data day2.xlsx')
df_day3 = pd.read_excel(r'C:\Users\lenovo\Desktop\Data_science\Data\xlsx data\Viewership data day3.xlsx')

app = Dash(__name__)

app.layout = html.Div([
    html.H2("Hi this is Juhil,"),
    html.P("This is householdermaster data"),
    dash_table.DataTable(
        data=df_master.to_dict('records'),
        columns=[{'name': col, 'id': col} for col in df_master.columns],
        page_size=10,
        filter_action='native',
        sort_action='native',
        style_table={'margin': 'auto', 'width': '60%'},
        style_cell={'textAlign': 'center'}
    ),
    html.P("This is householdindividual data"),
    dash_table.DataTable(
        data=df_individual.to_dict('records'),
        columns=[{'name': col, 'id': col} for col in df_individual.columns],
        page_size=10,
        filter_action='native',
        sort_action='native',
        style_table={'margin': 'auto', 'width': '60%'},
        style_cell={'textAlign': 'center'}
    ),
    html.P("This is Viewership data day 1"),
    dash_table.DataTable(
        data=df_day1.to_dict('records'),
        columns=[{'name': col, 'id': col} for col in df_day1.columns],
        page_size=10,
        filter_action='native',
        sort_action='native',
        style_table={'margin': 'auto', 'width': '60%'},
        style_cell={'textAlign': 'center'}
    ),
    html.P("This is Viewership data day 2"),
    dash_table.DataTable(
        data=df_day2.to_dict('records'),
        columns=[{'name': col, 'id': col} for col in df_day2.columns],
        page_size=10,
        filter_action='native',
        sort_action='native',
        style_table={'margin': 'auto', 'width': '60%'},
        style_cell={'textAlign': 'center'}
    ),
    html.P("This is Viewership data day 3"),
    dash_table.DataTable(
        data=df_day3.to_dict('records'),
        columns=[{'name': col, 'id': col} for col in df_day3.columns],
        page_size=10,
        filter_action='native',
        sort_action='native',
        style_table={'margin': 'auto', 'width': '60%'},
        style_cell={'textAlign': 'center'}
    )
])

if __name__ == '__main__':
    app.run(debug=True)
