# Documentation

## 1.User Stories

- As a data analyst, I want to to enrich the data so that data can be categorised into belt-zones so researchers can better understand the location of asteroids.
- As a researcher, I want to explore diameter distributions so I can understand how sizes vary between belt regions.
- As a data scientist, I want to explore the relationship between eccentricity and semi major axis so I can investigate how orbital shapes differ across orbit groups.
- As a scientist, I want to examine sigma values so I can compare uncertainty in orbital measurements.
- As an astronomer, I want to know how many asteroids are near-Earth objects so I can assess monitoring needs.

## 2. Goals and notes per step

## 2.1 Cleaning 

### notes

- Dataset was very large to the extent of slowing the computer down, two things had to be done first of all I made my clean csv into a database and connected it to a new folder asteroid_db. We can then query the columns we want using SQL.
- Load data was updated to make sure we run a query into the function and maintains a connection to our table.

### Extract - goals

- Get the data into CSV format first from kaggle so we can pass into a database
- Create a database with a table (our dataset) so we can run SQL commands to select the columns we want

### Transform - goals

- Rename columns so that each column has a clear name (some columns are very vague)
- Make sure all boolean columns are set to True or False
- Make sure Null values are filled with 0 or unknown depending on data types, filtering needs to be done when we want to remove specific rows on each page (eg: asteroids with no diameter or albedo data on page1)
- Remove any unneeded columns such as designation 


## 2.2 Page 1 — Physical Characteristics

### notes

- We now filter by just orbit class rather than both orbit class and zone type, zone type is now included within the scatter graph so we can better see which asteroids belong to which class
- Zero values in albedo and diameter caused problems so we need convert columns into numeric to make sure they are the correct datatypes and remove zeros since the fill na commands in cleaning used zeros to remove nulls.
- Metrics now include mean diameter and albedo with a count of asteroids with both known metrics included under the selectbox.

### goals

- Allow users to explore the correlation of diameter and albedo in a density heat map.
- Enable filtering by orbit class to focus on specific types of asteroids for a box plot showing diameter distribution.
- Present key metrics and top examples for quick insight, such as average diameter or albedo and the largest asteroids.
- Show the largest albedo/diameter per group selected in a table
- Ensure data quality by excluding missing or invalid values for diameter or albedo.


## 2.3 Page 2 - Orbital Mechanics

### notes

- Deviated from the plan slightly, a bar chart is now used to model orbital period years against belt zone or orbit class. Users can now select mean or median since TNO dominated in this category so it would be meaningful if we could have a some information on how many extreme values there are
- Next a scatter graph was made comparing eccentricity and semi major axis for each class. This allows us to see if there is a direct correlation between the two categories. Surprisingly, the correlations were very mixed, which revealed an interesting aspect of the dataset. This is because a more stretched orbit (Eccentricity) was expected to increase orbital distance.

### goals

- Explore the orbital characteristics of asteroids, including orbital period, eccentricity and semi-major axis.
- Allow users to compare groups (eg: by orbit class or belt zone) to see variations in orbital patterns.
- Visualise orbit years per class and measure eccentricity and semi-major axis to find any correlation.
- Show the longest orbit years per chosen class in a table

## 2.4 Page 3 - Orbital Accuracy

### notes

- Like the plan thst was made box plots where the user can filter orbit class or belt zone but orbit uncertainty was measured rather than each sigma value.
- A histogram was created to show distribution of uncertainty for all asteroids.
- Filtering had to be done to remove outliers because some asteroids had insanely high uncertainties.

### goals

- Create a box plot showing the distribution of asteroids in a group.
- Filter out outliers (Q3 + IQR) as to not include really high values, which could skew data.
- Plot a histogram to show distribution of all asteroids and create an appropriate number of bins
- Explain what orbit uncertainty is as this is a calculated field made during cleaning.

## 2.5 Page 4 - Proximity to Earth

### notes

- Updated cleaning script because there was an issue where unknowns was present, this is because the columns that were boolean were presented as strings but conversions were made to the correct data type.

### goals

- Plot a pie chart to show the percentage of near earth object and how many of those are hazardous.
- Plot a histogram to show how MOID distribution changes between near earth objects and non NEOs

## 2.6 - Tests

### Cleaning script

- Before dropping columns, it is essential to see if column renamings worked when the csv was cleaned. A sample dataframe was made with 3 columns that were needed to be renamed and 2 that didn't and only the correct columns needed to be renamed. 
- NEO and PHA also needed to be tested to see if Y and N was correctly mapped to their boolean values and if other columns went under the same process, we only need those two columns to change to True or False as they are the only boolean columns in the dataframe.
- Finally, a test needed to be done to see if semi major axis was correctly mapped to the correct belt zone.
- All passed

### Page one

- Created a dummy dataframe to simulate a the data going into page 1.
- Test if zeros get filtered out for diameter and albedo.
- Test to see if we can filter for orbit class so future pages can have interactivity in filtering.
- Test to see if mean calculations are correct for diameter and albedo.
- Test if the top 10 diameter and albedo is correct.
- All passed


## 3 Future Development

- Use AWS Kinesis or other streaming platforms to ingest live asteroid data from NASA or other space agencies and automatically update visualisations and metrics as new asteroids are discovered or orbital data changes.
- Map asteroid orbits in 3D orbits plots around the Sun. Visualise trajectories and potential Earth approach paths in interactive 3D charts.
- Include additional planetary objects such as comets or moons and create an enhanced dataset to accommodate this or allow filtering so users can see the object types they want.
- Integrate ML features such as predicting which objects can pass Earth soon or what is likely to become a hazard.


## 4 Challenges and Takeaways

- The dataset contained very unclear column names, often denoted as a single letter. Careful research had to be undertaken to discover what these letters meant in astrophysics. Even though research has been completed, there is still a small possibility that a certain letter could have meant something else or the units used for numeric columns are not standard practice in astrophysics.
- Some asteroids had missing values, meaning that data was not discovered by Scientists, where a 0 is denoted during cleaning, this symbolises that a piece of data was missing, this causes the risk of confusion for some users.
- Performance issues for pc, the dataset is very big so grouping or filtering needs to be done at each step to ensure that 1 million rows aren't being processed at once.


