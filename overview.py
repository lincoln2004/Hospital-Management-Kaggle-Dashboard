import streamlit as st 
import pandas as pd

import plotly.express as px 

import calendar 

from generators.main_generator import HospitalDataGenerator 

weekly = pd.read_csv('data/weekly.csv')
staff = pd.read_csv('data/staff.csv')

weekly['month'] = weekly.apply(lambda x: pd.to_datetime(f"{int(x['year'])}/{int(x['week'])}/1", format='%G/%V/%u'), axis=1).dt.month
#graph1

graph1_table = weekly.groupby('service')['satisfaction'].agg(['mean', 'median']).round(2).reset_index()


#graph2 

tmp = weekly.groupby('month')['service'].agg(['count']).reset_index()
tmp['month_name'] = tmp['month'].apply(lambda x: calendar.month_name[x])
tmp['month_name'] = pd.Categorical(tmp['month_name'], categories=list(calendar.month_name[1:13]), ordered=True)

graph2 = px.pie(tmp, names='month_name', values='count', category_orders={'month_name': list(calendar.month_name[1:13])})

graph2.update_layout(
title='Number of Services by Month',
template='presentation'
)

#graph3

tmp = weekly['service'].value_counts().reset_index()

graph3 = px.bar(tmp, x='service', y='count')

graph3.update_layout(
title='Service distribution',
template='ggplot2'
)

# graph4

tmp = staff.groupby(['service','role']).size().reset_index(name='count')

graph4 = px.sunburst(tmp, path=['service', 'role'], values='count')

graph4.update_layout(
title='Staff Team distribution by Department',
template='presentation'
)

st.set_page_config(
    page_title="➕ Hospital Management",
    layout="wide",      
    initial_sidebar_state="expanded" 
)

if st.sidebar.button('randomize'):
    
    generator = HospitalDataGenerator()
    generator.generate(2000, 1000, 500, 2025)

st.title('Overview of Hospital Management Metrics')
left, right = st.columns([1,2])

with left:
    
    st.plotly_chart(graph2)
    st.plotly_chart(graph3)
    
with right:
    
    st.plotly_chart(graph4)
    st.markdown("#### Satisfaction mean and median by Service")
    st.dataframe(graph1_table)
