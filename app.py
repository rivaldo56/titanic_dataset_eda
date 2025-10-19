import dash
from dash import dcc, html, Input, Output, callback
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np

# Load Titanic dataset
df = pd.read_csv('https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv')

# Data preprocessing
df['Age'].fillna(df['Age'].median(), inplace=True)
df['Embarked'].fillna(df['Embarked'].mode()[0], inplace=True)
df['Fare'].fillna(df['Fare'].median(), inplace=True)
df['Survived'] = df['Survived'].map({0: 'Died', 1: 'Survived'})
df['Pclass'] = df['Pclass'].map({1: '1st Class', 2: '2nd Class', 3: '3rd Class'})

# Initialize the Dash app
app = dash.Dash(__name__)

# Define color scheme
colors = {
    'background': '#f8f9fa',
    'text': '#212529',
    'primary': '#0d6efd',
    'success': '#198754',
    'danger': '#dc3545'
}

# App layout
app.layout = html.Div(style={'backgroundColor': colors['background'], 'fontFamily': 'Arial, sans-serif'}, children=[
    # Header
    html.Div([
        html.H1('🚢 Titanic Dataset - Interactive EDA Dashboard', 
                style={'textAlign': 'center', 'color': colors['text'], 'padding': '20px', 'marginBottom': '0'}),
        html.P('Explore and analyze the Titanic passenger data with interactive visualizations',
               style={'textAlign': 'center', 'color': '#6c757d', 'fontSize': '16px', 'marginTop': '0'})
    ], style={'backgroundColor': 'white', 'marginBottom': '20px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),
    
    # Dataset Overview Section
    html.Div([
        html.H2('📊 Dataset Overview', style={'color': colors['text'], 'marginBottom': '20px'}),
        html.Div([
            html.Div([
                html.H3(f"{len(df)}", style={'color': colors['primary'], 'margin': '0'}),
                html.P('Total Passengers', style={'margin': '5px 0 0 0', 'color': '#6c757d'})
            ], style={'backgroundColor': 'white', 'padding': '20px', 'borderRadius': '10px', 
                     'boxShadow': '0 2px 4px rgba(0,0,0,0.1)', 'textAlign': 'center', 'flex': '1', 'margin': '10px'}),
            
            html.Div([
                html.H3(f"{len(df[df['Survived'] == 'Survived'])}", style={'color': colors['success'], 'margin': '0'}),
                html.P('Survived', style={'margin': '5px 0 0 0', 'color': '#6c757d'})
            ], style={'backgroundColor': 'white', 'padding': '20px', 'borderRadius': '10px', 
                     'boxShadow': '0 2px 4px rgba(0,0,0,0.1)', 'textAlign': 'center', 'flex': '1', 'margin': '10px'}),
            
            html.Div([
                html.H3(f"{len(df[df['Survived'] == 'Died'])}", style={'color': colors['danger'], 'margin': '0'}),
                html.P('Died', style={'margin': '5px 0 0 0', 'color': '#6c757d'})
            ], style={'backgroundColor': 'white', 'padding': '20px', 'borderRadius': '10px', 
                     'boxShadow': '0 2px 4px rgba(0,0,0,0.1)', 'textAlign': 'center', 'flex': '1', 'margin': '10px'}),
            
            html.Div([
                html.H3(f"{(len(df[df['Survived'] == 'Survived']) / len(df) * 100):.1f}%", 
                       style={'color': colors['primary'], 'margin': '0'}),
                html.P('Survival Rate', style={'margin': '5px 0 0 0', 'color': '#6c757d'})
            ], style={'backgroundColor': 'white', 'padding': '20px', 'borderRadius': '10px', 
                     'boxShadow': '0 2px 4px rgba(0,0,0,0.1)', 'textAlign': 'center', 'flex': '1', 'margin': '10px'}),
        ], style={'display': 'flex', 'flexWrap': 'wrap', 'justifyContent': 'space-around'}),
    ], style={'padding': '20px', 'backgroundColor': 'white', 'margin': '20px', 
             'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),
    
    # Filters Section
    html.Div([
        html.H2('🔍 Interactive Filters', style={'color': colors['text'], 'marginBottom': '20px'}),
        html.Div([
            html.Div([
                html.Label('Select Class:', style={'fontWeight': 'bold', 'marginBottom': '5px'}),
                dcc.Dropdown(
                    id='class-filter',
                    options=[{'label': 'All Classes', 'value': 'All'}] + 
                            [{'label': c, 'value': c} for c in df['Pclass'].unique()],
                    value='All',
                    style={'width': '100%'}
                )
            ], style={'flex': '1', 'margin': '10px'}),
            
            html.Div([
                html.Label('Select Gender:', style={'fontWeight': 'bold', 'marginBottom': '5px'}),
                dcc.Dropdown(
                    id='gender-filter',
                    options=[{'label': 'All', 'value': 'All'}] + 
                            [{'label': g.capitalize(), 'value': g} for g in df['Sex'].unique()],
                    value='All',
                    style={'width': '100%'}
                )
            ], style={'flex': '1', 'margin': '10px'}),
            
            html.Div([
                html.Label('Age Range:', style={'fontWeight': 'bold', 'marginBottom': '5px'}),
                dcc.RangeSlider(
                    id='age-range',
                    min=df['Age'].min(),
                    max=df['Age'].max(),
                    value=[df['Age'].min(), df['Age'].max()],
                    marks={int(df['Age'].min()): str(int(df['Age'].min())),
                           int(df['Age'].max()): str(int(df['Age'].max()))},
                    tooltip={"placement": "bottom", "always_visible": True}
                )
            ], style={'flex': '1', 'margin': '10px'}),
        ], style={'display': 'flex', 'flexWrap': 'wrap'}),
    ], style={'padding': '20px', 'backgroundColor': 'white', 'margin': '20px', 
             'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),
    
    # Visualizations Section
    html.Div([
        html.Div([
            dcc.Graph(id='survival-rate-chart')
        ], style={'flex': '1', 'margin': '10px', 'backgroundColor': 'white', 
                 'padding': '20px', 'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),
        
        html.Div([
            dcc.Graph(id='age-distribution-chart')
        ], style={'flex': '1', 'margin': '10px', 'backgroundColor': 'white', 
                 'padding': '20px', 'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),
    ], style={'display': 'flex', 'flexWrap': 'wrap', 'margin': '20px'}),
    
    html.Div([
        html.Div([
            dcc.Graph(id='fare-distribution-chart')
        ], style={'flex': '1', 'margin': '10px', 'backgroundColor': 'white', 
                 'padding': '20px', 'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),
        
        html.Div([
            dcc.Graph(id='embarkation-chart')
        ], style={'flex': '1', 'margin': '10px', 'backgroundColor': 'white', 
                 'padding': '20px', 'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),
    ], style={'display': 'flex', 'flexWrap': 'wrap', 'margin': '20px'}),
    
    html.Div([
        html.Div([
            dcc.Graph(id='class-survival-chart')
        ], style={'flex': '1', 'margin': '10px', 'backgroundColor': 'white', 
                 'padding': '20px', 'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),
        
        html.Div([
            dcc.Graph(id='family-size-chart')
        ], style={'flex': '1', 'margin': '10px', 'backgroundColor': 'white', 
                 'padding': '20px', 'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),
    ], style={'display': 'flex', 'flexWrap': 'wrap', 'margin': '20px'}),
    
    html.Div([
        html.Div([
            dcc.Graph(id='correlation-heatmap')
        ], style={'flex': '1', 'margin': '10px', 'backgroundColor': 'white', 
                 'padding': '20px', 'borderRadius': '10px', 'boxShadow': '0 2px 4px rgba(0,0,0,0.1)'}),
    ], style={'display': 'flex', 'flexWrap': 'wrap', 'margin': '20px'}),
])

# Callback to update all charts based on filters
@app.callback(
    [Output('survival-rate-chart', 'figure'),
     Output('age-distribution-chart', 'figure'),
     Output('fare-distribution-chart', 'figure'),
     Output('embarkation-chart', 'figure'),
     Output('class-survival-chart', 'figure'),
     Output('family-size-chart', 'figure'),
     Output('correlation-heatmap', 'figure')],
    [Input('class-filter', 'value'),
     Input('gender-filter', 'value'),
     Input('age-range', 'value')]
)
def update_charts(selected_class, selected_gender, age_range):
    # Filter data based on selections
    filtered_df = df.copy()
    
    if selected_class != 'All':
        filtered_df = filtered_df[filtered_df['Pclass'] == selected_class]
    
    if selected_gender != 'All':
        filtered_df = filtered_df[filtered_df['Sex'] == selected_gender]
    
    filtered_df = filtered_df[(filtered_df['Age'] >= age_range[0]) & (filtered_df['Age'] <= age_range[1])]
    
    # 1. Survival Rate Pie Chart
    survival_counts = filtered_df['Survived'].value_counts()
    fig1 = px.pie(values=survival_counts.values, names=survival_counts.index,
                  title='Survival Rate Distribution',
                  color=survival_counts.index,
                  color_discrete_map={'Survived': colors['success'], 'Died': colors['danger']})
    fig1.update_traces(textposition='inside', textinfo='percent+label')
    
    # 2. Age Distribution by Survival
    fig2 = px.histogram(filtered_df, x='Age', color='Survived',
                       title='Age Distribution by Survival Status',
                       color_discrete_map={'Survived': colors['success'], 'Died': colors['danger']},
                       nbins=30, barmode='overlay', opacity=0.7)
    fig2.update_layout(xaxis_title='Age', yaxis_title='Count')
    
    # 3. Fare Distribution by Survival
    fig3 = px.box(filtered_df, x='Survived', y='Fare', color='Survived',
                  title='Fare Distribution by Survival Status',
                  color_discrete_map={'Survived': colors['success'], 'Died': colors['danger']})
    fig3.update_layout(xaxis_title='Survival Status', yaxis_title='Fare ($)')
    
    # 4. Embarkation Port Analysis
    embark_survival = filtered_df.groupby(['Embarked', 'Survived']).size().reset_index(name='Count')
    fig4 = px.bar(embark_survival, x='Embarked', y='Count', color='Survived',
                  title='Passenger Count by Embarkation Port',
                  color_discrete_map={'Survived': colors['success'], 'Died': colors['danger']},
                  barmode='group')
    fig4.update_layout(xaxis_title='Embarkation Port', yaxis_title='Passenger Count')
    
    # 5. Class vs Survival
    class_survival = filtered_df.groupby(['Pclass', 'Survived']).size().reset_index(name='Count')
    fig5 = px.bar(class_survival, x='Pclass', y='Count', color='Survived',
                  title='Survival Rate by Passenger Class',
                  color_discrete_map={'Survived': colors['success'], 'Died': colors['danger']},
                  barmode='group')
    fig5.update_layout(xaxis_title='Passenger Class', yaxis_title='Count')
    
    # 6. Family Size Analysis
    filtered_df_copy = filtered_df.copy()
    filtered_df_copy['FamilySize'] = filtered_df_copy['SibSp'] + filtered_df_copy['Parch'] + 1
    family_survival = filtered_df_copy.groupby(['FamilySize', 'Survived']).size().reset_index(name='Count')
    fig6 = px.bar(family_survival, x='FamilySize', y='Count', color='Survived',
                  title='Survival by Family Size',
                  color_discrete_map={'Survived': colors['success'], 'Died': colors['danger']},
                  barmode='group')
    fig6.update_layout(xaxis_title='Family Size', yaxis_title='Count')
    
    # 7. Correlation Heatmap
    df_numeric = df.copy()
    df_numeric['Survived'] = df_numeric['Survived'].map({'Survived': 1, 'Died': 0})
    df_numeric['Sex'] = df_numeric['Sex'].map({'male': 0, 'female': 1})
    df_numeric['Pclass'] = df_numeric['Pclass'].map({'1st Class': 1, '2nd Class': 2, '3rd Class': 3})
    df_numeric['Embarked'] = df_numeric['Embarked'].map({'S': 0, 'C': 1, 'Q': 2})
    
    corr_cols = ['Survived', 'Pclass', 'Sex', 'Age', 'SibSp', 'Parch', 'Fare']
    corr_matrix = df_numeric[corr_cols].corr()
    
    fig7 = px.imshow(corr_matrix,
                     labels=dict(color="Correlation"),
                     x=corr_cols,
                     y=corr_cols,
                     title='Feature Correlation Heatmap',
                     color_continuous_scale='RdBu_r',
                     aspect='auto')
    fig7.update_traces(text=corr_matrix.values.round(2), texttemplate='%{text}')
    
    return fig1, fig2, fig3, fig4, fig5, fig6, fig7

if __name__ == '__main__':
    app.run_server(debug=True, host='0.0.0.0', port=8050)
