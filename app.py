import pandas as pd
from dash import Dash, dash_table, html

# Load all Excel files into DataFrames
df_master = pd.read_excel(r'C:\Users\lenovo\Desktop\Data_science\Data\xlsx data\HouseHoldmasterdetail.xlsx')
df_individual = pd.read_excel(r'C:\Users\lenovo\Desktop\Data_science\Data\xlsx data\HouseholIndividualDetails.xlsx')
df_day1 = pd.read_excel(r'C:\Users\lenovo\Desktop\Data_science\Data\xlsx data\Viewership data day1.xlsx')
df_day2 = pd.read_excel(r'C:\Users\lenovo\Desktop\Data_science\Data\xlsx data\Viewership data day2.xlsx')
df_day3 = pd.read_excel(r'C:\Users\lenovo\Desktop\Data_science\Data\xlsx data\Viewership data day3.xlsx')


# Full data as list of tuples
data = [
    (5070, 'Auckland', '2', 1, 2930.361094092944, 72, 'F', 'SSC', 0, 0, 57, 0, 0, 0, 0, 0, 0, 50, 47, 0, 0, 0, 0),
    (5070, 'Auckland', '2', 3, 5934.608042411634, 57, 'M', 'SSC', 31, 0, 0, 0, 0, 0, 0, 0, 47, 0, 0, 0, 89, 0, 0),
    (5070, 'Auckland', '2', 4, 7917.782011253389, 54, 'F', 'SSC', 0, 0, 54, 0, 0, 0, 0, 70, 0, 0, 94, 0, 0, 0, 0),
    (5076, 'New York', '19', 3, 9111.194217548524, 50, 'M', 'HSC', 0, 0, 0, 89, 0, 0, 73, 0, 0, 0, 0, 88, 0, 0, 0),
    (5076, 'New York', '19', 4, 2086.7564695240912, 28, 'M', 'SSC', 0, 0, 0, 0, 6, 0, 0, 0, 0, 47, 0, 18, 0, 0, 0),
    (5076, 'New York', '19', 5, 3334.38248530168, 48, 'F', 'SSC', 0, 0, 0, 0, 38, 88, 0, 0, 0, 0, 20, 0, 0, 0, 0),
    (5123, 'New York', '23', 1, 2010.2189645800884, 52, 'M', 'SSC', 0, 38, 0, 0, 0, 0, 44, 0, 0, 0, 0, 0, 60, 0, 0),
    (5123, 'New York', '23', 2, 8313.386599424626, 10, 'F', 'HSC', 0, 0, 11, 0, 0, 0, 0, 0, 0, 92, 43, 0, 0, 0, 0),
    (5123, 'New York', '23', 4, 5340.632914388311, 14, 'M', 'HSC', 84, 0, 0, 0, 0, 0, 0, 0, 0, 99, 13, 0, 0, 0, 0),
    (5142, 'Dallas', '4', 3, 7370.415741668059, 47, 'M', 'SSC', 0, 0, 0, 24, 0, 0, 80, 0, 0, 0, 0, 39, 0, 0, 0)
]

#Column names matching your data fields
columns = [
    "id", "City", "Area", "INDIVIDUAL_ID", "STRATA_WEIGHT", "Age_in_years", "Sex", "Education",
    "day1_CH1", "day1_CH2", "day1_CH3", "day1_CH4", "day1_CH5",
    "day2_CH1", "day2_CH2", "day2_CH3", "day2_CH4", "day2_CH5",
    "day3_CH1", "day3_CH2", "day3_CH3", "day3_CH4", "day3_CH5"
]

# Create DataFrame
df = pd.DataFrame(data, columns=columns)

# Initialize Dash app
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
    ),

    html.P("Combine tables"),
    dash_table.DataTable(
        data=df.to_dict('records'),
        columns=[{'name': col, 'id': col} for col in df.columns],
        page_size=10,
        filter_action='native',
        sort_action='native',
        style_table={'margin': 'auto', 'width': '95%'},
        style_cell={'textAlign': 'center', 'minWidth': '100px'}
    )
    

])

if __name__ == '__main__':
    app.run(debug=True)
