import streamlit as st 
import pandas as pd 

import plotly.express as px 
import plotly.graph_objects as go
import calendar 


st.set_page_config(
    page_title="➕ Hospital Management",
    layout="wide",      
    initial_sidebar_state="expanded" 
)

st.title('Weekly Metrics:')

_, _, _, col4 = st.columns(list(range(1,5)))

with col4:
    month = st.selectbox('Month', list(calendar.month_name[1:13]), index=1)
    
weekly = pd.read_csv('data/weekly.csv')

filtered = weekly.copy()
filtered['month'] = weekly.apply(lambda x: pd.to_datetime(f"{int(x['year'])}-{int(x['week'])}-1", format='%G-%V-%u'), axis=1).dt.month
filtered['month'] = filtered['month'].apply(lambda x: calendar.month_name[x])
filtered = filtered[filtered['month'] == month]

tmp = filtered.groupby(['month','service']).size().reset_index(name='count')

graph1 = px.bar(tmp, x='service', y='count')

graph1.update_layout(title=f'Department distribution of {month}', template='presentation')

#graph2 

graph2 = go.Figure()

tmp = weekly.copy() 
tmp['month'] = weekly.apply(lambda x: pd.to_datetime(f"{int(x['year'])}-{int(x['week'])}-1", format='%G-%V-%u'), axis=1).dt.month
tmp['month'] = tmp['month'].apply(lambda x: calendar.month_name[x])

graph2.add_trace(
    go.Bar(x=list(calendar.month_name[1:13]), y=tmp['patient_admitted'], name='admitted')
)

graph2.add_trace(
    go.Bar(x=list(calendar.month_name[1:13]), y=tmp['patient_refused'], name='refused')
)

graph2.update_layout(
    barmode="stack",
    title="Patients Request admitted x refused"
)

left, right = st.columns([1,2])

with left:
    st.plotly_chart(graph2)

with right:
    st.plotly_chart(graph1)
    
st.write(weekly.describe())