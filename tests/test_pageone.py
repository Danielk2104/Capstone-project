import pandas as pd
import pytest

# Create a simulated dataframe based clean csv
@pytest.fixture
def mock_df():
    return pd.DataFrame({
        "full_name": ["Ast1", "Ast2", "Ast3", "Ast4"],
        "diameter_km": [10.0, 0.0, 5.5, 20.0],
        "albedo": [0.1, 0.0, 0.3, 0.2],
        "belt_zone": ["inner", "outer", "inner", "outer"],
        "orbit_class": ["MBA", "MBA", "NEA", "MBA"]
    })

# In the original script we remove zeros for diameter and albedo due to fillnas in cleaning
def test_non_zero_filtering(mock_df):
    filtered = mock_df[(mock_df["diameter_km"] > 0) & (mock_df["albedo"] > 0)]

    assert len(filtered) == 3
    assert (filtered["diameter_km"] > 0).all()
    assert (filtered["albedo"] > 0).all()
    
'''Test if we can filter for orbit class - this is important as future pages also rely on filtering
if we want to add interactivity '''
def test_orbit_class_filter(mock_df):
    orbit_class = "MBA"
    filtered = mock_df[mock_df["orbit_class"] == orbit_class]

    assert len(filtered) == 3
    assert (filtered["orbit_class"] == "MBA").all()

# Do a test calculation for the mean of albedo and diameter to see if our maths work
def test_metric_calculations(mock_df):
    filtered = mock_df[(mock_df["diameter_km"] > 0) & (mock_df["albedo"] > 0)]

    avg_diameter = filtered["diameter_km"].mean()
    avg_albedo = filtered["albedo"].mean()

    assert round(avg_diameter, 2) == round((10.0 + 5.5 + 20.0) / 3, 2)
    assert round(avg_albedo, 2) == round((0.1 + 0.3 + 0.2) / 3, 2)

# See if our top 10 table is giving the correct values using diameter as an example
def test_top_10_diameter(mock_df):
    top = mock_df.sort_values(by="diameter_km", ascending=False).head(2)

    assert top.iloc[0]["diameter_km"] == 20.0
    assert top.iloc[1]["diameter_km"] == 10.0

# Same as before but with albedo
def test_top_10_albedo(mock_df):
    top = mock_df.sort_values(by="albedo", ascending=False).head(2)

    assert top.iloc[0]["albedo"] == 0.3
    assert top.iloc[1]["albedo"] == 0.2
