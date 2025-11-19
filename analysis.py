import os
from pathlib import Path

import pandas as pd
import seaborn as sns
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parent
DATA_PATH = PROJECT_ROOT / "ThrowbackDataThursday Week 11 - Film Genre Stats.csv"
FIGURES_DIR = PROJECT_ROOT / "figures"


def load_data(csv_path: Path) -> pd.DataFrame:
    if not csv_path.exists():
        raise FileNotFoundError(
            f"Dataset not found at {csv_path}. "
            "Make sure you have a data/movies.csv file with the film-genre stats columns."
        )

    df = pd.read_csv(csv_path)
    # normalize column names
    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(r"[^0-9a-z]+", "_", regex=True)
    )

    required_cols = {
        "genre",
        "year",
        "movies_released",
        "gross",
        "tickets_sold",
        "inflation_adjusted_gross",
    }
    missing = required_cols - set(df.columns)
    if missing:
        raise ValueError(
            f"Missing required columns in CSV: {', '.join(sorted(missing))}. "
            "Expected ThrowbackDataThursday film-genre stats structure."
        )

    # ensure numeric types where appropriate
    numeric_cols = [
        "year",
        "movies_released",
        "gross",
        "tickets_sold",
        "inflation_adjusted_gross",
    ]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["genre", "year", "movies_released"])

    return df


def ensure_output_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def plot_movies_per_year_top_genres(df: pd.DataFrame, top_n: int = 5) -> None:
    """Stacked bar of movies released per year for top genres."""
    ensure_output_dir(FIGURES_DIR)

    top_genres = df.groupby("genre")["movies_released"].sum().sort_values(ascending=False).head(top_n).index
    df_top = df[df["genre"].isin(top_genres)]

    year_genre_counts = (
        df_top.pivot_table(
            index="year",
            columns="genre",
            values="movies_released",
            aggfunc="sum",
            fill_value=0,
        )
        .sort_index()
    )

    ax = year_genre_counts[top_genres].plot(
        kind="bar",
        stacked=True,
        figsize=(12, 6),
    )
    ax.set_title("Movies Released per Year (Top Genres)")
    ax.set_xlabel("Year")
    ax.set_ylabel("Number of Movies Released")
    plt.tight_layout()
    out_path = FIGURES_DIR / "movies_per_year_top_genres_stacked_bar.png"
    plt.savefig(out_path, dpi=300)
    plt.close()


def plot_gross_trend_top_genres(df: pd.DataFrame, top_n: int = 5) -> None:
    """Line plot of inflation-adjusted gross by year for top genres."""
    ensure_output_dir(FIGURES_DIR)

    top_genres = (
        df.groupby("genre")["inflation_adjusted_gross"]
        .sum()
        .sort_values(ascending=False)
        .head(top_n)
        .index
    )
    df_top = df[df["genre"].isin(top_genres)]

    plt.figure(figsize=(12, 6))
    sns.lineplot(
        data=df_top,
        x="year",
        y="inflation_adjusted_gross",
        hue="genre",
        marker="o",
    )
    plt.title("Inflation-Adjusted Gross by Year (Top Genres)")
    plt.xlabel("Year")
    plt.ylabel("Inflation-Adjusted Gross")
    plt.tight_layout()
    out_path = FIGURES_DIR / "gross_trend_top_genres.png"
    plt.savefig(out_path, dpi=300)
    plt.close()


def plot_tickets_vs_gross(df: pd.DataFrame) -> None:
    """Scatter of tickets sold vs inflation-adjusted gross sized by movies released."""
    ensure_output_dir(FIGURES_DIR)

    plt.figure(figsize=(8, 6))
    sns.scatterplot(
        data=df,
        x="tickets_sold",
        y="inflation_adjusted_gross",
        hue="genre",
        size="movies_released",
        alpha=0.7,
    )
    plt.title("Tickets Sold vs Inflation-Adjusted Gross")
    plt.xlabel("Tickets Sold")
    plt.ylabel("Inflation-Adjusted Gross")
    plt.tight_layout()
    out_path = FIGURES_DIR / "tickets_vs_gross_scatter.png"
    plt.savefig(out_path, dpi=300)
    plt.close()


def main() -> None:
    print(f"Loading data from {DATA_PATH}...")
    df = load_data(DATA_PATH)
    print(f"Loaded {len(df)} rows.")

    print("Creating movies per year (stacked bar) plot for top genres...")
    plot_movies_per_year_top_genres(df, top_n=5)

    print("Creating gross trend by year for top genres plot...")
    plot_gross_trend_top_genres(df, top_n=5)

    print("Creating tickets vs gross scatter plot...")
    plot_tickets_vs_gross(df)

    print(f"All figures saved to {FIGURES_DIR}.")


if __name__ == "__main__":
    main()
