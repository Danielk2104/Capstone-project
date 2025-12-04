# Asteroid Analysis & Visualisation App

## Dataset Information
- Source:  https://www.kaggle.com/datasets/sakhawat18/asteroid-dataset
- Size: 476.8 MB
- Number of rows/columns: 958524 x 43, clean version adds 2 new columns
- Description of the asteroid data: 

This dataset was selected (the NASA Asteroid Dataset from Kaggle) for this project because it is comprehensive with nearly 1 million rows of asteroid data with multiple features for aggregations and grouping. The dataset includes both physical characteristics (diameter, albedo) and orbital parameters (eccentricity, semi-major axis, inclination, orbital period), allowing us to explore a wide range of analyses. Its size and complexity make it suitable for demonstrating data cleaning, filtering, visualization and interactive dashboard techniques in Python with Pandas, Streamlit, and Plotly. Additionally, the dataset’s richness supports both company-specific and broader astronomical insights, giving our app educational and analytical value.

## Tech Stack
- Python
- Pandas
- Streamlit
- Plotly
- SQL

## Project Structure

### Page 1 - Physical Characteristics 

This page allows users to explore the physical properties of asteroids from NASA’s large dataset (~1M rows).

#### Features

- Filter by Orbit Class
- Users can select a specific orbit class to focus the analysis.

#### Visualisations

- Box Plot: Displays the distribution of asteroid diameters for the selected orbit class.
- Scatter Plot: Shows the relationship between asteroid diameter and albedo, colored by belt zone.

#### Metrics

- Average Albedo
- Average Diameter
- Number of Asteroids in the selected orbit class with valid diameter and albedo.
- Top 10 Tables with expanders to view the top 10 asteroids by Albedo and by Diameter.

#### Insights

- Most orbit classes have asteroids with a low diameter and low-middle albedo, indicating that these diameter plays a role in light reflected from the asteroids but some unexpected results occured, such as IMBs having a slightly higher albedo than usual so there are more measures in play that affect albedo.

### Page 2

This page allows users to explore the orbital characteristics of asteroids, including orbital period (in years), eccentricity and semi-major axis. It helps visualise how asteroids move in the Solar System.

#### Features

- Filter by Orbit Class or Belt Zone
- Users can select a category to group by (orbit class or belt zone) for analysis.

#### Visualisations

- Bar Chart: Displays the average orbital period (in years) per selected category (orbit class or belt zone) and chosen metric (Median or Mean).
- Table showing which asteroid had the longest orbit per group (belt zone or orbit class)
- Scatter Plot: Plots eccentricity versus semi-major axis, with points colored by the selected belt_zone.

#### Insights

- Median outer belt orbital period is only a year higher than inner belt, implying potential overlap in orbit times between belts, this means the semi major axis may have an effect in determining orbit times.
- TJNs have a much higher orbital period, there is 1 asteroid with 6 million year orbit!
- A correlation was somewhat expected between semi major axis and eccentricity but data is very dispersed between classes, implying more factors are needed to affect orbit years.

### Page 3

This page focuses on analysing orbit uncertainty, a key indicator used by NASA to express the reliability of an asteroid's predicted trajectory.

#### Features

- Filter by Category so users can choose to explore orbit uncertainty grouped by belt zone or orbit_class.
- Extremely high uncertainty values  are detected using the Interquartile Range method and removed to keep the plots meaningful. This prevents unusual extreme values from flattening the rest of the distribution.
- The number of removed outliers is displayed to the user.

#### Visualisations

- Box Plot to show the distribution of orbit uncertainty for each belt zone or orbit class.
- Histogram displays how orbit uncertainty values are distributed across all asteroids after outlier filtering.

#### Insights

- Outer belt asteroids have a slightly higher orbit uncertainty, probably due to further away asteroids being less accurate to measure.
- TJNs have the highest median orbit class, possibly due to 1 asteroid having a 6 million year orbit, skewing the data.
- Most orbit uncertainties is between 25-25 microns, uncertainties are slightly left-skewed.

### Page 4

#### Features

- Filter by NEOs when using the histogram
- Table showing the top 10 MOID asteroids in NEO/non-NEO, depending on selection

#### Visualisations

- 2 Pi charts, 1 shows the percentage of Near Earth Objects(NEOs) in the dataset, the other shows the percentage of NEOs that are hazardous
- A histogram to show the distribution of minimum orbit intersection distance (MOID) for asteroids in NEO and non NEOs

#### Metrics

- Mean and median MOIDs in NEO/non-NEO

#### Insights

- The distribution in non-NEOs is much larger as expected with the MOIDs starting at 1, most are within 1-3 where as NEOs are mostly between 0.1-0.3, 10x less.
- Only 2.39% asteroids are NEOs and 0.216% of those are hazardous

### Running the app 

```bash
pip install -r requirements.txt
streamlit run app.py