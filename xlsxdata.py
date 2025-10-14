import pandas as pd
import sqlite3  # Change if using a different database
from dash import Dash, dash_table, html

# Load Excel data as before
df_master = pd.read_excel(r'C:\Users\lenovo\Desktop\Data_science\Data\xlsx data\HouseHoldmasterdetail.xlsx')
df_individual = pd.read_excel(r'C:\Users\lenovo\Desktop\Data_science\Data\xlsx data\HouseholIndividualDetails.xlsx')
df_day1 = pd.read_excel(r'C:\Users\lenovo\Desktop\Data_science\Data\xlsx data\Viewership data day1.xlsx')
df_day2 = pd.read_excel(r'C:\Users\lenovo\Desktop\Data_science\Data\xlsx data\Viewership data day2.xlsx')
df_day3 = pd.read_excel(r'C:\Users\lenovo\Desktop\Data_science\Data\xlsx data\Viewership data day3.xlsx')

# Connect to your database (update the path or connection string as needed)
conn = sqlite3.connect('Household.db')

# Your SQL query
query = '''
SELECT
  h.id,
  h.City,
  h.Area,
  i.INDIVIDUAL_ID,
  i.STRATA_WEIGHT,
  i.Age_in_years,
  i.Sex,
  i.Education,
  v1.CH1 as day1_CH1,
  v1.CH2 as day1_CH2,
  v1.CH3 as day1_CH3,
  v1.CH4 as day1_CH4,
  v1.CH5 as day1_CH5,
  v2.CH1 as day2_CH1,
  v2.CH2 as day2_CH2,
  v2.CH3 as day2_CH3,
  v2.CH4 as day2_CH4,
  v2.CH5 as day2_CH5,
  v3.CH1 as day3_CH1,
  v3.CH2 as day3_CH2,
  v3.CH3 as day3_CH3,
  v3.CH4 as day3_CH4,
  v3.CH5 as day3_CH5
FROM
  HouseHoldTable AS h
INNER JOIN
  IndividualDetails AS i ON h.id = i.HH_ID
INNER JOIN (
  SELECT
    HH_ID,
    INDIVIDUAL_ID,
    CASE WHEN Channels_viewed = 'CH1' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH1,
    CASE WHEN Channels_viewed = 'CH2' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH2,
    CASE WHEN Channels_viewed = 'CH3' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH3,
    CASE WHEN Channels_viewed = 'CH4' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH4,
    CASE WHEN Channels_viewed = 'CH5' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH5   
  FROM ViewershipDataDay1
  GROUP BY HH_ID, INDIVIDUAL_ID
) AS v1 ON h.id = v1.HH_ID AND i.INDIVIDUAL_ID = v1.INDIVIDUAL_ID
INNER JOIN (
  SELECT
    HH_ID,
    INDIVIDUAL_ID,
    CASE WHEN Channels_viewed = 'CH1' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH1,
    CASE WHEN Channels_viewed = 'CH2' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH2,
    CASE WHEN Channels_viewed = 'CH3' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH3,
    CASE WHEN Channels_viewed = 'CH4' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH4,
    CASE WHEN Channels_viewed = 'CH5' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH5
  FROM ViewershipDataDay2
  GROUP BY HH_ID, INDIVIDUAL_ID
) AS v2 ON h.id = v2.HH_ID AND i.INDIVIDUAL_ID = v2.INDIVIDUAL_ID
INNER JOIN (
  SELECT
    HH_ID,
    INDIVIDUAL_ID,
    CASE WHEN Channels_viewed = 'CH1' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH1,
    CASE WHEN Channels_viewed = 'CH2' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH2,
    CASE WHEN Channels_viewed = 'CH3' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH3,
    CASE WHEN Channels_viewed = 'CH4' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH4,
    CASE WHEN Channels_viewed = 'CH5' THEN Viewership_Duration_in_minutes ELSE 0 END AS CH5
  FROM ViewershipDataDay3
  GROUP BY HH_ID, INDIVIDUAL_ID
) AS v3 ON h.id = v3.HH_ID AND i.INDIVIDUAL_ID = v3.INDIVIDUAL_ID
'''

# Fetch query results into DataFrame
df_combined = pd.read_sql_query(query, conn)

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
    
    # code for the last table ie( Merging of all the tables(xlsx files))

    html.P("This is the combined view of all the tables"),
    dash_table.DataTable(
        data=df_combined.to_dict('records'),
        columns=[{'name': col, 'id': col} for col in df_combined.columns],
        page_size=10,
        filter_action='native',
        sort_action='native',
        style_table={'margin': 'auto', 'width': '100%'},
        style_cell={'textAlign': 'center'}
    )
])

if __name__ == '__main__':
    app.run(debug=True)
