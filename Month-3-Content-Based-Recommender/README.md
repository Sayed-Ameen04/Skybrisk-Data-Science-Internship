# Month 3: Content-Based Movie Recommendation System

Project for the Skybrisk Data Science Internship (Month 3).

## Project description

A startup wants a basic recommendation engine that suggests movies based on movie descriptions, genres, cast and keywords. This project builds a content-based recommender: every movie is turned into a text "tags" column, the tags are converted into vectors, and cosine similarity is used to find the movies most similar to the one the user picks.

## Objectives

- Load, inspect, merge and clean the TMDB datasets
- Extract genres, keywords and cast from the JSON columns
- Build a `tags` column and clean the text
- Vectorize the tags and calculate cosine similarity
- Write a `recommend(title)` function that returns the top 5 movies
- Save the vectorizer and similarity data with pickle
- (Optional) A small Streamlit app

## Technologies

Python, Pandas, NumPy, Scikit-learn (CountVectorizer, cosine similarity), Matplotlib, Pickle, Streamlit.

## Dataset

TMDB 5000 Movie Dataset from Kaggle. Both files are included in this folder:

- `tmdb_5000_movies.csv` (4803 movies, 20 columns)
- `tmdb_5000_credits.csv` (4803 rows: movie_id, title, cast, crew)

The files are merged on the movie id. Three titles appear twice in the data (Batman, Out of the Blue, The Host), so the first row of each is kept, which leaves 4800 movies.

## Workflow

1. Load both CSV files and inspect them (shape, missing values, duplicates)
2. Merge on movie id and keep only the columns needed
3. Fill the 3 missing overviews with empty text and remove repeated titles
4. Read the JSON columns (genres, keywords, top 3 cast names)
5. Remove spaces inside names (so `Sam Worthington` becomes one token) and join overview, genres, keywords and cast into `tags`
6. Clean the text: lowercase, remove accents, apostrophes and punctuation
7. `CountVectorizer` with 5000 features and English stop words
8. Cosine similarity between all movies
9. Keep the 50 most similar movies per movie and save them
10. `recommend(title)` returns 5 titles, and handles titles that are not in the dataset
11. Test with real titles, save and reload the pickle files

## Memory note

The full similarity matrix (4800 x 4800) is about 88 MB even as float32, which is too big to save in a GitHub repository comfortably. So `similarity.pkl` stores only the top 50 most similar movies (indices and scores) for each movie, plus the list of titles. The file is under 3 MB and is enough because the recommender only returns 5 movies.

## Folder contents

| File | Description |
|------|-------------|
| `Movie_Recommendation_System.ipynb` | Main notebook with the full project |
| `summary.md` | Summary of the work and findings |
| `requirements.txt` | Python libraries needed |
| `tmdb_5000_movies.csv`, `tmdb_5000_credits.csv` | Original datasets |
| `count_vectorizer.pkl` | Fitted CountVectorizer |
| `similarity.pkl` | Titles with the top 50 similar movies (indices and scores) for each movie |
| `app.py` | Optional Streamlit app |
| `plots/` | Plots saved by the notebook (genre counts, tag length, similarity scores) |

## How to run

1. Install the libraries (Python 3.9 or newer):
   ```bash
   pip install -r requirements.txt
   ```
2. Open the notebook and run all cells from top to bottom. It uses relative paths, so run it from this folder:
   ```bash
   jupyter notebook Movie_Recommendation_System.ipynb
   ```
   Running the notebook creates `count_vectorizer.pkl`, `similarity.pkl` and the `plots/` images again.
3. Run the Streamlit app (needs `similarity.pkl`, so run the notebook first if the file is missing):
   ```bash
   streamlit run app.py
   ```

If `count_vectorizer.pkl` gives an error when loading on your computer, it was probably saved with a different scikit-learn version. Run the notebook again to create a new one. The app does not use this file; it only needs `similarity.pkl`.

## Example

```python
recommend("The Dark Knight Rises")
# ['The Dark Knight', 'Batman Begins', 'Batman Returns', 'Batman', 'Batman & Robin']
```

## Limitations

- Only text features are used (no ratings, popularity, year or director)
- The Streamlit app is simple and does not show movie posters (the dataset has no poster links and a poster API needs a key)
- Movies with no keywords or cast (412 and 43 movies) depend mostly on their overview
