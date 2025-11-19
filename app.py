from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for, send_from_directory, flash
import pandas as pd

from analysis import (
    PROJECT_ROOT,
    FIGURES_DIR,
    load_data,
    plot_movies_per_year_top_genres,
    plot_gross_trend_top_genres,
    plot_tickets_vs_gross,
)

app = Flask(__name__)
app.secret_key = "dev-secret-key"  # for flashing messages; replace for production

UPLOAD_FOLDER = PROJECT_ROOT / "uploads"
UPLOAD_FOLDER.mkdir(exist_ok=True)


@app.route("/", methods=["GET", "POST"])
def index():
    figures = []
    if request.method == "POST":
        if "file" not in request.files:
            flash("No file part in the request.")
            return redirect(request.url)
        file = request.files["file"]
        if file.filename == "":
            flash("No file selected.")
            return redirect(request.url)

        upload_path = UPLOAD_FOLDER / "uploaded_movies.csv"
        file.save(upload_path)

        try:
            # Load and process the uploaded CSV
            df = pd.read_csv(upload_path)
            df.to_csv(PROJECT_ROOT / "data" / "movies.csv", index=False)

            df_loaded = load_data(PROJECT_ROOT / "data" / "movies.csv")
            plot_movies_per_year_top_genres(df_loaded, top_n=5)
            plot_gross_trend_top_genres(df_loaded, top_n=5)
            plot_tickets_vs_gross(df_loaded)

            figures = [
                "movies_per_year_top_genres_stacked_bar.png",
                "gross_trend_top_genres.png",
                "tickets_vs_gross_scatter.png",
            ]
            flash("Genre stats analysis complete. Scroll down to see the plots.")
        except Exception as e:
            flash(f"Error processing file: {e}")

    return render_template("index.html", figures=figures)


@app.route("/figures/<path:filename>")
def figures(filename):
    return send_from_directory(FIGURES_DIR, filename)


if __name__ == "__main__":
    app.run(debug=False, port=5001)
