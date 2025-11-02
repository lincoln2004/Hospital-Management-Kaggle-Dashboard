import streamlit as st 
import pandas as pd 

import plotly.express as px

staff = pd.read_csv('data/staff.csv')

st.title('Staff Metrics')

tmp = staff.groupby('role').size().reset_index(name='count')
graph1 = px.bar(tmp, x='role', y='count', color_discrete_sequence=["orange"])

graph1.update_layout(title='Distribution of staff by Role')

tmp = staff.groupby('service').size().reset_index(name='count')
graph2 = px.bar(tmp, x='service', y='count', color_discrete_sequence=["blue"])

graph2.update_layout(title='Distribution of staff by Service')

left, right = st.columns([1,2])

with left:
    st.plotly_chart(graph1)
    
with right:
    st.plotly_chart(graph2)