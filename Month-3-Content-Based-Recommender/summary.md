# Month 3 Summary: Content-Based Movie Recommendation System

## Work completed

- Loaded the TMDB 5000 movies and credits files (4803 rows each) and merged them on the movie id. All 4803 movies found a match.
- Cleaning: the movies file has 3 missing overviews (filled with empty text) and 3 titles that appear twice (Batman, Out of the Blue, The Host). I kept the first row of each, which left 4800 movies. There were no duplicate rows or duplicate ids.
- Extracted the names from the JSON columns for genres, keywords and cast (top 3 actors only).
- Created a `tags` column from overview, genres, keywords and cast, with spaces removed inside names so each name is one token. Then cleaned the text (lowercase, accents, apostrophes and punctuation removed).
- Vectorized with `CountVectorizer` (5000 features, English stop words). The matrix is 4800 x 5000 and about 99.4% of it is zeros.
- Calculated cosine similarity and wrote `recommend(title)`, which returns the top 5 similar movies and handles titles that are not in the dataset.
- Saved `count_vectorizer.pkl` and `similarity.pkl`, loaded them again and checked that the recommendations stayed the same.
- Added a simple Streamlit app (`app.py`) with a searchable movie dropdown and a Recommend button.

## Important findings

- The full similarity matrix is about 88 MB as float32. Keeping only the top 50 neighbours per movie takes about 2.75 MB, and `similarity.pkl` is about 2.9 MB.
- Sequels and franchises are recommended very well, for example:
  - The Dark Knight Rises: The Dark Knight, Batman Begins, Batman Returns, Batman, Batman & Robin
  - The Avengers: Avengers: Age of Ultron, Captain America: Civil War, Iron Man 3, Captain America: The First Avenger, Iron Man
  - Harry Potter and the Chamber of Secrets: five other Harry Potter movies (Prisoner of Azkaban, Order of the Phoenix, Goblet of Fire, Philosopher's Stone, Half-Blood Prince)
- Results are weaker for movies without a clear series. Toy Story gives Toy Story 2 and 3 first, then loosely related movies (Bride Wars, Max Keeble's Big Move, Spirit: Stallion of the Cimarron). Avatar gives Titan A.E., Small Soldiers, Independence Day, Ender's Game and Aliens vs Predator: Requiem.
- Similarity scores are low in general (the top scores for Avatar are about 0.25), because each movie has only around 66 words in its tags on average.
- 412 movies have no keywords, 43 have no cast and 28 have no genres.
- Drama (2295), Comedy (1721), Thriller (1274), Action (1154) and Romance (894) are the most common genres.
- Checking all 4800 titles with `recommend()` gave 5 different valid movies each time, and none returned the movie itself. A misspelled title ("Avatarr") gave a "did you mean" suggestion, and unknown titles, an empty string and a number were handled without errors.

## Testing

The notebook runs from the first cell to the last one using only the two CSV files in the folder. The Streamlit app logic was tested with the pickle file, but screenshots of the running app are not included.

## What could be improved

- Try `TfidfVectorizer` or word stemming instead of plain word counts
- Add the director and use more cast members
- Combine the similarity score with ratings or popularity
- Show movie posters using the TMDB API (needs an API key)
