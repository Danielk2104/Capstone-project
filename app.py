import streamlit as st
import os
from utils.load_data import load_data

st.set_page_config(
    page_title="Asteroid Analytics Home Page",
    page_icon="☄️",
    layout="wide"
)

df = load_data("SELECT full_name, diameter_km, albedo, belt_zone, orbit_class FROM asteroids")  

st.title("Asteroid Analytics Home Page")
st.markdown("Explore NASA's large asteroid dataset of nearly 1 Million records!")

st.image(os.path.join(os.getcwd(),"static","asteroid_image_for_hp.webp"))

st.write("""This app allows you to explore the physical, orbital and safety characteristics
of asteroids from NASA's asteroid dataset.""")

st.divider()

with st.expander("View a sample of the dataset"):
    st.dataframe(df.sample(10), use_container_width=True)
    
no_diameter_or_albedo = df[(df["albedo"] == 0.0) & (df["diameter_km"] == 0.0)].shape[0]
st.write(f"There are {no_diameter_or_albedo} asteroids with no recorded diameter or albedo. These will be filtered out on the next page!")

st.write("Missing values could be due to: Asteroid being too small or dark meaning thermal modelling can not be done")
st.write("Another reason could be is that the asteroid was only detected for long enough to only compute an orbit or were provisional discoveries")