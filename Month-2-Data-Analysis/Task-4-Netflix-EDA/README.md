# Task 4 – Netflix Titles Exploratory Data Analysis

## Objective
Explore the Netflix titles dataset to understand its content mix, release patterns, genres, countries, and content ratings.

## Dataset
- File: `netflix_titles.csv`
- Original size: 8,807 rows and 12 columns
- Main fields include title, type, director, cast, country, date added, release year, rating, duration, and genres.

## Work completed
1. Inspected dataset structure, data types, missing values, and duplicate show IDs.
2. Converted `date_added` into a datetime column.
3. Filled missing descriptive values in director, cast, country, rating, and duration with `Unknown`.
4. Added `content_type`, `is_movie`, `release_decade`, `date_added_year`, `date_added_month`, and `primary_country`.
5. Compared movies and TV shows, release-year trends, genres, country representation, content ratings, and titles added over time.
6. Included a basic linear trend projection as an exploratory exercise.

## Main files
- `Netflix_Exploratory_Analysis.ipynb` – complete analysis notebook.
- `cleaned_netflix_titles.csv` – cleaned dataset with engineered columns.
- `summary.md` – key findings from the dataset.
- `plots/` – visualizations generated when the notebook is run.

## How to run
1. Keep the notebook and source CSV in this folder.
2. Install the packages listed in the parent `requirements.txt`.
3. Open `Netflix_Exploratory_Analysis.ipynb` in Jupyter Notebook or VS Code.
4. Run all cells from top to bottom. The notebook creates the `plots` folder and saves the charts and cleaned CSV output.

## Note
The dataset is a snapshot and does not represent Netflix's current catalogue. The simple linear projection is illustrative only and should not be treated as a forecast of Netflix's future content strategy.
