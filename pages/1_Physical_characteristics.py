import streamlit as st
import plotly.express as px
import pandas as pd
import os, sys

# This makes sure we get utils load data function and prevent module not found errors
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.load_data import load_data

st.title("Physical Characteristics")

# Load relevant columns 
df = load_data("""
    SELECT full_name, diameter_km, albedo, belt_zone, orbit_class
    FROM asteroids
    WHERE (diameter_km > 0) and (albedo > 0)
""")

orbit_class = st.selectbox("Select Orbit Class", sorted(df["orbit_class"].unique()))
filtered_df = df[df["orbit_class"] == orbit_class]

st.write(f"Number of asteroids in {orbit_class} (with a known diameter and albedo): {len(filtered_df)}")

# If dataframe is empty for an orbit class, display something to avoid errors
if filtered_df.empty:
    st.warning("No data available for this selection.")
else:
    fig1 = px.box(
        filtered_df,
        x="orbit_class",
        y="diameter_km",
        title=f"Asteroid Diameters in Orbit Class {orbit_class}",
        points=False
    )
    st.plotly_chart(fig1, use_container_width=True)

    fig2 = px.density_heatmap(
        filtered_df,
        x = "diameter_km",
        y = "albedo",
        title = f"albedo vs diameter of orbit class {orbit_class}",
        histfunc = "count"
    )
    
    st.plotly_chart(fig2, use_container_width=True)
    
    st.write("Albedo is the amount of light reflected from the asteroid where 1 means reflects all light")
    
    st.divider()
    
    # Makes two columns to display metrics and tables for diameter and albedo
    col1,col2 = st.columns(2)
    with col1:
        st.metric("Average albedo", round(filtered_df["albedo"].mean(),3))
        with st.expander("View Top 10 asteroids with largest Albedo"):
            st.dataframe(filtered_df[["full_name","albedo"]].sort_values(by="albedo",ascending=False).head(10))
    with col2:
        st.metric("Average diameter", round(filtered_df["diameter_km"].mean(),3))
        with st.expander("View Top 10 asteroids with largest Diameter"):
            st.dataframe(filtered_df[["full_name","diameter_km"]].sort_values(by="diameter_km",ascending=False).head(10))

