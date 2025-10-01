
import streamlit as st
import pandas as pd

st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers")

# Load data
df = pd.read_csv(r'H:\JIBU PASKALI\OneDrive - Chemonics\Desktop\PLP CODING\PYTHON\week 8 assgn\notebooks\metadata.csv')
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['publish_year'] = df['publish_time'].dt.year

year_range = st.slider("Select year range", 2019, 2025, (2020, 2021))
df_filtered = df[(df['publish_year'] >= year_range[0]) & (df['publish_year'] <= year_range[1])]

year_counts = df_filtered['publish_year'].value_counts().sort_index()
st.bar_chart(year_counts)

if 'journal' in df_filtered.columns:
    top_journals = df_filtered['journal'].value_counts().head(10)
    st.write('Top 10 Journals:')
    st.bar_chart(top_journals)

st.write('Sample Data:')
st.dataframe(df_filtered.head())
