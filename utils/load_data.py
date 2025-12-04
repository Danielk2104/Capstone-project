import duckdb
import streamlit as st

@st.cache_resource
def get_connection():
    return duckdb.connect("asteroid_db/asteroids.db")

@st.cache_data
def load_data(query: str):
    con = get_connection()
    return con.execute(query).df()