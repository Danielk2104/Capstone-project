import streamlit as st
import plotly.express as px
import pandas as pd
import os, sys

# This makes sure we get utils load data function and prevent module not found errors
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.load_data import load_data

st.title("Orbital Accuracy")

# Load relevant columns 
df = load_data("""
    SELECT full_name, belt_zone, orbit_class, orbit_uncertainty
    FROM asteroids
    WHERE orbit_uncertainty > 0
""")

category = st.selectbox("Choose a category",["belt_zone","orbit_class"])

filtered_df = df.copy()

# Filter out outlier asteroids as some asteroids have crazy high uncertainty
Q1 = filtered_df["orbit_uncertainty"].quantile(0.25)
Q3 = filtered_df["orbit_uncertainty"].quantile(0.75)
IQR = Q3 - Q1
upper_bound = Q3 + 1.5 * IQR  
filtered_df = filtered_df[filtered_df["orbit_uncertainty"] <= upper_bound]

st.write(f"Filtered out {958524 - len(filtered_df)} outliers with orbit uncertainty > {upper_bound}")

fig = px.box(
    filtered_df,
    x=category,
    y="orbit_uncertainty",
    color=category,
    title=f"Distribution of orbit uncertainty per {category}",
    points=False
)

st.plotly_chart(fig, use_container_width=True)

st.divider()

st.header("Distribution of orbit uncertainty for all asteroids")

fig2 = px.histogram(
    filtered_df,
    x="orbit_uncertainty",
    nbins=50,
    title="Distribution of Orbit Uncertainty"
)
st.plotly_chart(fig2, use_container_width=True)      

st.write("Orbit uncertainty indicates how accurately an asteroid’s position can be predicted")
st.write("Low values mean the orbit is well-constrained, meaning it's observed many times or for many years")
st.write("Whereas higher values usually mean the asteroid is faint, newly discovered or observed only briefly.")
