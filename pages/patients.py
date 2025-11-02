import streamlit as st
import pandas as pd 


import plotly.express as px 
import plotly.graph_objects as go

import calendar 

#graph1

patients = pd.read_csv('data/patients.csv')
reassign_categories = {'ICU': 'Very Serious', 'surgery': 'Serious', 'emergency': 'Moderate', 'general_medicine': 'General'}

tmp = patients[['service']]
tmp['service'] = tmp['service'].map(reassign_categories)
tmp = tmp['service'].value_counts().reset_index()

graph1 = px.bar(tmp, x='service', y='count', color_discrete_sequence=px.colors.qualitative.D3)

graph1.update_layout(
title='Number of Patients by Arrival Severity',
template='presentation'
)

#graph2

tmp = patients['age'].value_counts().reset_index()

graph2 = px.histogram(tmp, x='age', y='count', color_discrete_sequence=px.colors.qualitative.Vivid)

graph2.update_layout(
title='Histogram of Age',
template='presentation'
)

#graph3

tmp = pd.DataFrame()
tmp['arrival_date'] = pd.to_datetime(patients['arrival_date'])
tmp['month'] = tmp['arrival_date'].dt.month
tmp['month'] = tmp['month'].apply(lambda x: calendar.month_name[x])

tmp = tmp.groupby('month').size().reset_index(name='count')
tmp["month"] = pd.Categorical(tmp["month"], categories=list(calendar.month_name[1:13]), ordered=True)
tmp = tmp.sort_values("month")

graph3 = go.Figure()

graph3.add_trace(
    go.Scatter(
        x=tmp['month'], y=tmp['count']
    )
)

graph3.update_layout(
    title='Patient Arrivals by Month',
    template='presentation'
)

st.set_page_config(
    page_title="➕ Hospital Management",
    layout="wide",      
    initial_sidebar_state="expanded" 
)

st.title('Patients Metrics')

left, right = st.columns([1,2])
    
with left:
    st.plotly_chart(graph1)
    st.plotly_chart(graph3)
    
with right:
    st.plotly_chart(graph2)
    
st.write(patients.describe())