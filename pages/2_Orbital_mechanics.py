import streamlit as st
import plotly.express as px
import pandas as pd
import os, sys

# This makes sure we get utils load data function and prevent module not found errors
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.load_data import load_data

st.title("Orbital Mechanics")

# Load relevant columns 
df = load_data("""
    SELECT full_name, orbital_period_years, belt_zone, orbit_class, eccentricity,
    semi_major_axis, inclination_deg
    FROM asteroids
    WHERE (semi_major_axis > 0) and (eccentricity > 0)
""")

category = st.selectbox("Choose a category",["belt_zone","orbit_class"])

agg = st.selectbox("Choose Aggregation",["Median","Mean"])

if agg == "Mean":
    category_df = df.groupby(category)["orbital_period_years"].mean().reset_index()
else:
    category_df = df.groupby(category)["orbital_period_years"].median().reset_index()

fig = px.bar(
    category_df,
    x=category,
    y="orbital_period_years",
    color=category,
    title=f"{agg} Orbital Period (years) per {category}",
)

st.plotly_chart(fig, use_container_width=True)

with st.expander("Longest orbit per group"):
    max_per_group = df.groupby(category)["orbital_period_years"].idxmax()
    longest_orbits = df.loc[max_per_group, ["full_name", category, "orbital_period_years"]]
    longest_orbits = longest_orbits.sort_values(by="orbital_period_years", ascending=False)
    st.dataframe(longest_orbits)
    
st.divider()

orbit_class = st.selectbox("Select an orbit class",sorted(df["orbit_class"].unique()))
filtered_df = df[df["orbit_class"] == orbit_class]

fig2 = px.density_heatmap(
    filtered_df,
    x="eccentricity",
    y="semi_major_axis",
    nbinsx=40,
    nbinsy=40,
    title=f"Eccentricity vs Semi-Major Axis for orbit class {orbit_class}"
)

st.plotly_chart(fig2, use_container_width=True)

st.write("Eccentricity is how stretched the orbit is where 1 is a perfect circle")
st.write("Semi major axis is the average orbital distance from the sun where 1 au is the distance from the earth to the sun")
