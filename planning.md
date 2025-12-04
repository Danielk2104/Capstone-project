# Project Planning Document

## 1.Overview

- The project will be about analysing the asteroid dataset from kaggle and making a streamlit app to create interactive visualisations, showcasing analysis of asteroid eccentricity, mean motion diameter, mass and other numeric data. 

- The dataset will also consist of columns, useful for grouping, such as belt-zone, potentially hazardous and near-earth object (these columns will be created during the cleaning process). 

- This dataset was chosen because of the extensive amount of numeric data to analyse, this means the app can display a variety of information about the geology, behaviours and even the threat level of the asteroids. 

- The aim of this project is to create an approximately 4 page streamlit app that explores as many asteroid metric as possible. Each page will explore a different theme such as orbit, uncertainty, location, geology. Success of this project will mean the user (intended for space enthusiasts) have a better understanding of how different asteroids behave and their rough location in our solar system, in an interactive way.

## 2.Project plan

### 2.1.Cleaning

- Data is mostly clean but changes need to be made, such as most numeric columns do not include the 0 when writing floats, eg: values are denoted as .2 rather than 0.2, therefore numeric and float columns need to be detected and converted into the more appropriate format for visual aesthetic in the app.

- Columns have vague names so research must be done to identify what they mean in astrophysics.

- Null values appear in alot of columns. String columns need to be filled with unknown and numeric columns as 0.

- Columns such as belt-zones, orbit-uncertainty are created because belt-zones gives more useful information on asteroid location, orbit-uncertainty will take into account the average of the uncertainty columns.

- Whitespace in some columns need removing, a .strip() should work.

- Boolean column need standardising from Y/N to boolean values.

### 2.2.Page 1 — Physical Characteristics

- Explore the physical structure of asteroids using size, brightness, albedo and belt classifications.

- Visualisations include histograms of distribution of asteroid diameter_km grouped by belt_zone and orbit_class to allow for comparison between inner/middle/outer belt populations.

- Scatter Plot for diameter_km vs albedo colour-coded by belt_zone or orbit_class to explore reflectivity vs size relationships.

- Table including top 20 largest asteroids by diameter_km including absolute_magnitude for comparison.

- Metrics displayed will be average albedo, mean diameter, median diameter, total number of asteroids in selected filters, average diameter_sigma (diameter error) per belt zone and orbit class.

### 2.3.Page 2 — Orbital Mechanics

- Analyse how asteroids move by examining their orbital period, shape, tilt, and size.

- Planned visualisations include histograms of the distribution of orbital_period_days with metrics showing mean + median orbital period.

- Interactive Scatter plots of semi_major_axis vs eccentricity / inclination controlled by sliders for range selection to shows how orbital shape changes across asteroid groups.

- Metrics Displayed will be average orbital period (days & years), largest and smallest semi_major_axis based on selected ranges and average eccentricity & average inclination.

### 2.4.Page 3 — Orbit Accuracy & Uncertainty

- Evaluate measurement uncertainty and orbital accuracy using sigma fields and RMS values.

- Visualisations include boxplots for selected sigma field (sigma_e, sigma_i, sigma_a, etc.)with optional toggles to remove extreme outliers for cleaner distribution.

- Bar Chart showing average orbit_uncertainty per orbit_class or belt_zone.

- Table showing a sorted list of highest and lowest uncertainty asteroids.

- Metrics Displayed will be highest orbit_uncertainty,lowest orbit_uncertainty, highest orbit_rms and average uncertainty per class.

### 2.5.Page 4 — Earth Proximity & Hazard Assessment

- Identify near-Earth objects and hazardous asteroids using MOID and classification flags.

- Visualisations include Pie charts showing % and count of near earth objects and % and count of potentially hazardous objects.

- Scatter Plots showing minimum_orbit_intersection_distance_au (MOID_AU) vs diameter_km colour-coded by hazard status or NEA status.

- Table showing a full list of NEAs / hazardous asteroids.

- Metrics Displayed will be closest MOID (in AU and lunar distances), number of NEAs, number of potentially hazardous asteroids and percentage of NEAs and PHAs in the dataset.