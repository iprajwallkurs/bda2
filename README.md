# Film Industry Success: Genres and Ratings

This project explores how movie genres relate to IMDb-style ratings and release trends over time.

## Project Structure

- `analysis.py`  
  Main analysis script. Loads a movie dataset and generates visualizations.
- `requirements.txt`  
  Python dependencies.
- `data/movies.csv`  
  **You provide this.** A CSV with at least: `title`, `genres`, `year`, `rating`, optionally `runtime_minutes` and `gross`.
- `figures/`  
  Generated plots are saved here.

## Expected Columns in `data/movies.csv`

Required:
- `title`  
- `genres` (pipe-separated string like `Action|Adventure` or a single genre)  
- `year` (integer year of release)  
- `rating` (IMDb-style rating, typically 0–10)

Optional but supported:
- `runtime_minutes` (integer)  
- `gross` (numeric, box office revenue)

## Setup

1. Create a virtual environment (optional but recommended):

```bash
python -m venv .venv
source .venv/bin/activate  # on Windows: .venv\\Scripts\\activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Add your dataset:

- Create a `data` folder in the project root (next to `analysis.py`).
- Place your CSV file there and name it `movies.csv`:

```text
movie/
  analysis.py
  requirements.txt
  README.md
  data/
    movies.csv
```

## Run the Analysis

From the project root (`movie/`):

```bash
python analysis.py
```

This will:

1. Load `data/movies.csv`.
2. Clean and preprocess the data (including deriving a `primary_genre`).
3. Generate and save the following visualizations into the `figures/` folder:

- `ratings_by_genre_boxplot.png` – Boxplot of ratings by primary genre.
- `ratings_by_genre_violin.png` – Violin plot of ratings by primary genre.
- `runtime_vs_rating_scatter.png` – Scatter plot of runtime vs rating with trend line (if `runtime_minutes` is available).
- `movies_per_year_top5_genres_stacked_bar.png` – Stacked bar chart of number of movies per year for the top 5 genres.

## Web Frontend (Flask)

You can also use a simple web interface to upload a CSV and view the generated plots.

### Start the Web App

From the project root (`movie/`):

```bash
export FLASK_APP=app.py  # on Windows: set FLASK_APP=app.py
flask run
```

Then open the URL shown in the terminal (typically http://127.0.0.1:5000/).

On the page you can:

- Upload a CSV file with the same expected columns as `data/movies.csv`.
- Trigger the analysis from the browser.
- View the generated plots directly on the page.

## Notes

- If your dataset uses different column names (e.g. `imdb_score` instead of `rating`), you can edit `analysis.py` to adapt the column mapping.
- If you want to work interactively, you can also create a Jupyter notebook and copy the code from `analysis.py` into different cells.
