import streamlit as st
import plotly.express as px
import pandas as pd
import os, sys

# This makes sure we get utils load data function and prevent module not found errors
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.load_data import load_data

# Load relevant columns 
df = load_data("""
    SELECT full_name, belt_zone, orbit_class, near_earth_object, potentially_hazardous, minimum_orbit_intersection_distance_au
    FROM asteroids
""")


st.title("Proximity to Earth")

st.subheader("Proximity of Asteroids close to Earth and how many are hazardous")

neo_count = df["near_earth_object"].value_counts()
haz_count = df["potentially_hazardous"].value_counts()

col1,col2 = st.columns(2)
with col1:
    fig = px.pie(
    neo_count,
    names=["Non-NEO","NEO"],
    values=neo_count.values,
    title="Near-Earth Objects (NEO) vs Non-NEO Asteroids"
)
    st.plotly_chart(fig, use_container_width=True)


with col2:
    fig2 = px.pie(haz_count,
                  names=["Non-Hazardous","Hazardous"], 
                  values=haz_count.values,
                  title="Hazardous NEOs vs Non hazardous NEOs")
    st.plotly_chart(fig2, use_container_width=True)
    
st.divider()

st.subheader("How far away are NEOs and non NEOS from Earth?")

is_neo = st.radio("Near Earth Object (Yes/No)", df["near_earth_object"].unique())

if is_neo == True:
    filtered_df = df[df["near_earth_object"]==True]
    fig3 = px.histogram(filtered_df, x="minimum_orbit_intersection_distance_au", nbins=50,
                   title="MOID (Minimum Orbit Intersection Distance)")
    
    st.plotly_chart(fig3, use_container_width=True)
    
    cola,colb = st.columns(2)
    with cola:
        st.metric("Median MOID", filtered_df["minimum_orbit_intersection_distance_au"].median())
    with colb:
        st.metric("Mean MOID", filtered_df["minimum_orbit_intersection_distance_au"].mean())
    
    with st.expander("Furthest 10 NEO asteroids"):
        st.dataframe(filtered_df[["full_name","orbit_class","minimum_orbit_intersection_distance_au"]].sort_values("minimum_orbit_intersection_distance_au",ascending=False).head(10))
        
else:
    filtered_df = df[df["near_earth_object"]==False]
    fig3 = px.histogram(filtered_df, x="minimum_orbit_intersection_distance_au", nbins=50,
                   title="MOID (Minimum Orbit Intersection Distance)")
    
    st.plotly_chart(fig3, use_container_width=True)
    
    cola,colb = st.columns(2)
    with cola:
        st.metric("Median MOID", filtered_df["minimum_orbit_intersection_distance_au"].median())
    with colb:
        st.metric("Mean MOID", filtered_df["minimum_orbit_intersection_distance_au"].mean())
    
    with st.expander("Furthest 10 Non-NEO asteroids"):
        st.dataframe(filtered_df[["full_name","orbit_class","minimum_orbit_intersection_distance_au"]].sort_values("minimum_orbit_intersection_distance_au",ascending=False).head(10))
