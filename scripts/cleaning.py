import pandas as pd

def clean_asteroid_data(input_path: str, output_path: str):
    df = pd.read_csv(input_path)

    # replace whitespace with _ in column names for readability
    df.columns = (
        df.columns.str.strip()
                  .str.lower()
                  .str.replace(" ", "_")
    )

    rename_cols = {
        "id": "asteroid_id",
        "spkid": "spk_id",
        "full_name": "full_name",
        "pdes": "designation",
        "neo": "near_earth_object",
        "pha": "potentially_hazardous",
        "h": "absolute_magnitude",
        "diameter": "diameter_km",
        "epoch": "epoch_jd",
        "epoch_cal": "epoch_calendar",
        "e": "eccentricity",
        "a": "semi_major_axis",
        "q": "perihelion_distance",
        "i": "inclination_deg",
        "om": "longitude_ascending_node",
        "w": "argument_of_perihelion",
        "ma": "mean_anomaly",
        "ad": "aphelion_distance",
        "n": "mean_motion",
        "tp": "time_of_perihelion",
        "per": "orbital_period_days",
        "per_y": "orbital_period_years",
        "moid": "minimum_orbit_intersection_distance_au",
        "moid_ld": "minimum_orbit_intersection_distance_ld",
        "class": "orbit_class",
        "rms": "orbit_rms"
    }
    df.rename(columns=rename_cols, inplace=True)

    # Drop useless columns
    if "prefix" in df.columns:
        df.drop(columns=["prefix"], inplace=True)

    if "designation" in df.columns:
        df.drop(columns=["designation"], inplace=True)

    # Create belt zone
    df["belt_zone"] = df["semi_major_axis"].apply(
        lambda x: "inner_belt" if x < 2.5 else "outer_belt"
    )

    # Create orbit uncertainty
    sigma_cols = [c for c in df.columns if c.startswith("sigma_")]
    df["orbit_uncertainty"] = df[sigma_cols].mean(axis=1)

    # Strip whitespace from strings
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    # Convert boolean columns
    bool_cols = ["near_earth_object", "potentially_hazardous"]
    for col in bool_cols:
        if col in df.columns:
            df[col] = df[col].map({"Y": True, "N": False})

    # Fill remaining nulls
    for col in df.columns:
        if df[col].dtype in ["float64", "int64"]:
            df[col].fillna(0, inplace=True)
        elif col in bool_cols:
            df[col].fillna(False, inplace=True)
        else:
            df[col].fillna("Unknown", inplace=True)

    df.to_csv(output_path, index=False)

    return df

if __name__ == "__main__":
    clean_asteroid_data(
        "data/raw/asteroids.csv",
        "data/clean/asteroids_clean.csv"
    )
