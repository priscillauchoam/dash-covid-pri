import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="DashCovidPri", layout="wide")

df_covid = pd.read_csv('WHO_time_series.csv', sep=',')

df_covid = pd.read_csv('WHO_time_series.csv', sep=',')

st.title("DASHCOVID: Um Dashboard sobre os Dados de COVID-19 - 2020")

df_covid['Date_reported'] = pd.to_datetime(df_covid['Date_reported'])

fig1 = px.line(df_covid, x = 'Date_reported', y = 'Cumulative_cases',
               color = 'Country',
               labels = {'Country': 'País'},
               title = 'Número de Casos Acumulados de Covid-19 por País')

fig1.update_layout(xaxis_title = 'Data', yaxis_title = 'Número de Casos')
fig1.show()

st.plotly_chart(fig1, use_container_width=True)
