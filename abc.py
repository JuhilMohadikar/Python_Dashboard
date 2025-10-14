import sqlite3
import pandas as pd
import dash
from dash import html, dcc, dash_table,callback
from householddata import query
import plotly.express as px

import torch
from transformers import pipeline
from dash.dependencies import Input, Output, State

pipe = pipeline(
    "text-generation",
    model="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    torch_dtype=torch.bfloat16,
    device_map="auto"
)

# Initialize conversation history with the system prompt
conversation_history = [
    {
        "role": "system",
        "content": "You are a friendly chatbot who always responds in the style of a pirate",
    }
]


# Connect to the SQLite database
conn = sqlite3.connect('Household.db')
cursor = conn.cursor()

# Execute the query
cursor.execute(query)

# Fetch all rows
rows = cursor.fetchall()

# Load the data into a pandas DataFrame with column names
columns = [description[0] for description in cursor.description] # Get column names
df = pd.DataFrame(rows, columns=columns)
df.columns = df.columns.str.lower()

# Round strata_weight column
df['strata_weight'] = df['strata_weight'].round(2)

# Close the connection
cursor.close()
conn.close()

# Aggregations
df_bar = df.groupby(['city', 'sex'], as_index=False)['strata_weight'].sum()
df_line = df[df['city'] == 'Auckland'].groupby('individual_id', as_index=False)['strata_weight'].mean()
df_multi_bar = df.groupby(['city', 'education'], as_index=False)['strata_weight'].sum()


# Initialize the Dash app
app = dash.Dash(__name__)


# Bar chart: Average strata_weight by city and gender

bar_fig = px.bar(
    df_bar, x='city', y='strata_weight', color='sex', barmode='group',
    title='Strata Weight by City and Gender', text_auto=True,
    color_discrete_sequence=['#63b9fa', '#ef893b'],
    labels={'strata_weight': 'Strata Weight', 'city': 'City', 'sex': 'Sex'},
    template='plotly_white', width=800, height=500,
).update_layout(                                                                                #layout customization
    title_font=dict(size=20, color='darkblue'), xaxis_title='City', yaxis_title='Strata Weight',
    legend=dict(orientation='h', y=1.02, x=1, xanchor='right', bgcolor='rgba(255,255,255,0)'),
    bargap=0.1, bargroupgap=0.1, plot_bgcolor='white'
)

# Histogram: Age distribution

hist_fig = px.histogram(
    df, x='age_in_years', nbins=10, title="Age Distribution",
    color_discrete_sequence=['#00CC96'],# Custom bar color
    opacity=0.8, #Bar transparency
    labels={'age_in_years': 'Age (Years)', 'count': 'Number of Individuals'},
    template='plotly_white', # Clean and modern background
    width=800, height=500, text_auto=True
).update_layout(                                                                                    #layout customization
    title_font=dict(size=20, color='darkgreen'), xaxis_title='Age (Years)', yaxis_title='Frequency',
    bargap=0.1, plot_bgcolor='white'
).update_traces(marker_line_color='black', marker_line_width=1.2)# Optional: style bar edges for better readability

# Line graph

line_fig = px.line(
    df_line, x='individual_id', y='strata_weight', title="Strata Weight by Individual ID (Auckland)",
    markers=True
).update_layout(
    title_font=dict(size=20, color='#1f77b4'), xaxis_title='Individual ID', yaxis_title='Strata Weight',
    plot_bgcolor='white', width=800, height=500, xaxis_tickangle=0,
    margin=dict(l=60, r=20, t=60, b=40), showlegend=False
).update_traces(
    line=dict(color='#636EFA', width=3), marker=dict(symbol='circle', size=7, color='#EF553B')
)

# Multiple Bar Chart: strata_weight by city and education

multi_bar_fig = px.bar(
    df_multi_bar, x='city', y='strata_weight', color='education', barmode='group',
    title="Strata Weight by City and Education", text_auto=True,
    color_discrete_sequence=['#636EFA', '#EF553B', '#00CC96', '#AB63FA'],# custom color palette
    labels={'strata_weight': 'Strata Weight', 'city': 'City', 'education': 'Education'},
    template='plotly_white', width=1200, height=500
).update_layout(
    title_font=dict(size=20, color='darkblue'), xaxis_title='City', yaxis_title='Strata Weight',
    legend=dict(title='Education', orientation='h', y=1.05, x=1, xanchor='right', bgcolor='rgba(255,255,255,0)'),
    bargap=0.15, #Set gap between bars 
    bargroupgap=0.05, # Gap between groups
    plot_bgcolor='white'
).update_traces(marker_line_color='black', marker_line_width=1.2)


# Data Table with styling
table = dash_table.DataTable(
    columns=[{'name': i, 'id': i} for i in df.columns],
    data=df.to_dict('records'),
    #page_size=10,
    style_table={'overflowX': 'auto','overflowY': 'scroll','margin': 'auto', 'maxWidth': '100%','maxHeight': '400px',},
    style_header={'backgroundColor': '#2a7aaf', 'color': 'white', 'fontWeight': 'bold', 'border': '1px solid black'},
    style_cell={
        'textAlign': 'center', 'minWidth': '80px', 'maxWidth': '150px', 'whiteSpace': 'normal',
        'fontFamily': 'Arial, sans-serif', 'fontSize': '12px', 'padding': '2px'
    },
    style_data={'border': '1px solid grey'}
)

# --- Add toggle controls without changing the original code structure ---
chatbox_initial_style = {
    'position': 'fixed', 'bottom': '20px', 'right': '20px', 'width': '300px',
    'backgroundColor': '#f0f4f8', 'padding': '10px', 'boxShadow': '0 0 10px rgba(0,0,0,0.2)',
    'borderRadius': '8px', 'zIndex': '1000', 'display': 'block'
}

chatbot_icon_style = {
    'position': 'fixed', 'bottom': '20px', 'right': '20px', 'width': '64px', 'height': '64px',
    'backgroundColor': '#85c1e9', 'borderRadius': '50%', 'display': 'none',
    'justifyContent': 'center', 'alignItems': 'center', 'boxShadow': '0 0 8px #ebebeb', 'zIndex': '1010', 'cursor': 'pointer'
}

dashboard_style = {
    'backgroundColor': '#f0f4f8',
    'fontFamily': "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif",
    'padding': '15px 20px',
    'color': '#34495e',
    'minHeight': '100vh'  # Full viewport height for neatness
}

tab_style = {
    'fontSize': '16px',
    'padding': '10px 20px',
    'border': '1px solid #bbb',
    'borderBottom': 'none',
    'backgroundColor': '#e6f0ff',
    'color': '#2c3e50',
    'cursor': 'pointer',
    'transition': 'background-color 0.3s ease'
}

tab_selected_style = {
    'backgroundColor': '#153d58',
    'color': 'white',
    'borderTop': '2px solid #2980b9',
    'borderBottom': 'none',
    'fontSize': '16px',
    'padding': '10px 20px',
}

# Dashboard layout
app.layout = html.Div([
    html.Div([
        html.H1('Household Analysis Dashboard', style={'color': '#3d4556', 'margin-bottom': '3px'})
    ], style={'padding': '20px 20px 0 20px'}),

    dcc.Tabs([
        dcc.Tab(label='Data Table',style=tab_style, selected_style=tab_selected_style, children=[
            html.Div([
                html.H2('Data Table', style={'color': '#3d4556', 'margin-bottom': '10px'}),
                table,
            ], style={'margin': '10px 10px 10px 10px', 'background': 'white', 'border-radius': '8px', 'box-shadow': '1px 1px 8px #ebebeb'}),
        ]),
        dcc.Tab(label='Bar Chart',style=tab_style, selected_style=tab_selected_style, children=[
            html.Div([
                dcc.Graph(figure=bar_fig, config={"displayModeBar": False})
            ], style={'display': 'flex', 'justifyContent': 'center', 'alignItems': 'center'})
        ]),
        dcc.Tab(label='Histogram',style=tab_style, selected_style=tab_selected_style, children=[
            html.Div([
                dcc.Graph(figure=hist_fig, config={"displayModeBar": False})
            ], style={'display': 'flex', 'justifyContent': 'center', 'alignItems': 'center'})
        ]),
        dcc.Tab(label='Line Graph',style=tab_style, selected_style=tab_selected_style, children=[
            html.Div([
                dcc.Graph(figure=line_fig, config={"displayModeBar": False})
            ], style={'display': 'flex', 'justifyContent': 'center', 'alignItems': 'center'})
        ]),
        dcc.Tab(label='Multiple Bar Chart',style=tab_style, selected_style=tab_selected_style, children=[
            html.Div([
                dcc.Graph(figure=multi_bar_fig, config={"displayModeBar": False})
            ], style={'display': 'flex', 'justifyContent': 'center', 'alignItems': 'center'})
        ]),
    ], style={'margin': '20px 10px'}),


# --- Chatbox controls: Add toggle button and store ---
    dcc.Store(id='chatbox-visible', data=True),

    # Floating chatbot icon
    html.Button('🤖', id='chatbot-icon', style=chatbot_icon_style, n_clicks=0),

   
    html.Div([
        html.Button('−', id='minimize-chatbox', n_clicks=0, style={     #--------------------------------- Chatbox with minimize icon
            'position': 'absolute', 'right': '10px', 'top': '4px', 'width': '30px', 'height': '30px',
            'borderRadius': '50%', 'backgroundColor': '#eee', 'fontSize': '16px', 'zIndex': '1100'
        }),
        html.Div(id='chat-history', style={
            'height': '200px', 'overflowY': 'auto', 'padding': '10px',
            'border': '1px solid #ccc', 'backgroundColor': 'white', 'marginBottom': '8px'
        }),
        dcc.Textarea(
            id='chat-input', placeholder='Type your message here...',
            style={'width': '100%', 'height': '50px', 'resize': 'none'}
        ),
        html.Button('Send', id='send-button', n_clicks=0,
                    style={'marginTop': '5px', 'width': '100%'})
    ], style={
        'position': 'fixed', 'bottom': '20px', 'right': '20px', 'width': '300px',
        'backgroundColor': '#f9f9f9', 'padding': '10px', 'boxShadow': '0 0 10px rgba(0,0,0,0.2)',
        'borderRadius': '8px', 'zIndex': '1000'
    }, id='chatbox-container')


], style={'backgroundColor': '#f6f8fa', 'font-family': 'Segoe UI, Arial, sans-serif', 'padding': '0', 'margin': '0'})


# Add controls to build the interaction

# Chatbot callback
@app.callback(
    Output('chat-history', 'children'),
    Input('send-button', 'n_clicks'),
    State('chat-input', 'value'),
    State('chat-history', 'children')
)
def update_chat(n_clicks, user_input, current_history):
    if n_clicks == 0 or not user_input:
        # On initial load or if input empty, just return current history
        return current_history

    # Append user's message to conversation history
    conversation_history.append({"role": "user", "content": user_input})

    # Format prompt for TinyLlama using chat template
    prompt = pipe.tokenizer.apply_chat_template(
        conversation_history, tokenize=False, add_generation_prompt=True
    )

    # Generate chatbot response
    outputs = pipe(prompt, max_new_tokens=256, do_sample=True, temperature=0.7, top_k=50, top_p=0.95)

    # Extract the bot's generated reply text (remove prompt prefix)
    bot_response = outputs[0]["generated_text"]
    bot_response = bot_response[len(prompt):].strip()

    # Append bot's response to conversation history
    conversation_history.append({"role": "assistant", "content": bot_response})

    # Prepare the chat display list with styled Divs
    chat_display = []
    for msg in conversation_history[1:]:  # Skip system prompt
        if msg["role"] == "user":
            chat_display.append(
                html.Div(
                    f'User: {msg["content"]}',
                    style={'textAlign': 'right', 'padding': '5px', 'color': 'blue'}
                )
            )
        elif msg["role"] == "assistant":
            chat_display.append(
                html.Div(
                    f'Pirate Bot: {msg["content"]}',
                    style={'textAlign': 'left', 'padding': '5px', 'color': 'green'}
                )
            )

    return chat_display
   
# Add controls to the chat bot
@app.callback(
    Output('chatbox-container', 'style'),
    Output('chatbot-icon', 'style'),
    Input('minimize-chatbox', 'n_clicks'),
    Input('chatbot-icon', 'n_clicks'),
    prevent_initial_call=True
)
def toggle_chatbox(min_n, icon_n):
    ctx = dash.callback_context
    chatbox_style = chatbox_initial_style.copy()
    icon_style = chatbot_icon_style.copy()
    trigger = ctx.triggered[0]['prop_id'].split('.')[0] if ctx.triggered else None
    if trigger == 'minimize-chatbox':
        chatbox_style['display'] = 'none'
        icon_style['display'] = 'flex'
    elif trigger == 'chatbot-icon':
        chatbox_style['display'] = 'block'
        icon_style['display'] = 'none'
    return chatbox_style, icon_style


# Run the app
if __name__ == '__main__':
    app.run(debug=True)
