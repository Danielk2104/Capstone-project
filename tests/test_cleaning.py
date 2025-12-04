import pandas as pd
import os, sys

# Allow imports from cleaning script
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.cleaning import clean_asteroid_data

# Test if columns are renamed correctly
def test_column_renaming(tmp_path):
    test_csv = tmp_path / "test.csv"
    output_csv = tmp_path / "out.csv"

    df = pd.DataFrame({
        "diameter": [1.2],
        "neo": ["Y"],
        "pha": ["N"],
        "semi_major_axis": [2.4],
        "sigma_1": [0.5]
    })

    df.to_csv(test_csv, index=False)

    cleaned = clean_asteroid_data(test_csv, output_csv)

    assert "diameter_km" in cleaned.columns
    assert "near_earth_object" in cleaned.columns
    assert "potentially_hazardous" in cleaned.columns

# Test to see is neo and pha was being mapped to their boolean values 
def test_boolean_conversion(tmp_path):
    test_csv = tmp_path / "test.csv"
    output_csv = tmp_path / "out.csv"

    df = pd.DataFrame({
        "neo": ["Y", "N"],
        "pha": ["N", "Y"],
        "semi_major_axis": [2.0, 3.0],
        "sigma_1": [1, 2]
    })

    df.to_csv(test_csv, index=False)
    cleaned = clean_asteroid_data(test_csv, output_csv)

    assert cleaned["near_earth_object"].tolist() == [True, False]
    assert cleaned["potentially_hazardous"].tolist() == [False, True]

# Test to see if semi major axis is being mapped to belt zone
def test_belt_zone_assignment(tmp_path):
    test_csv = tmp_path / "test.csv"
    output_csv = tmp_path / "out.csv"

    df = pd.DataFrame({
        "semi_major_axis": [2.0, 3.0],
        "sigma_1": [1, 1]
    })

    df.to_csv(test_csv, index=False)
    cleaned = clean_asteroid_data(test_csv, output_csv)

    assert cleaned["belt_zone"].tolist() == ["inner_belt", "outer_belt"]
