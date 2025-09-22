# imdb_top25_scraper.py
import requests
import pandas as pd
from bs4 import BeautifulSoup

def scrape_imdb_top25(output_file="imdb_top25.csv"):
    url = "https://www.imdb.com/chart/top/"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/114.0.0.0 Safari/537.36"
    }

    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    # Get first 25 movies
    movies = soup.select("li.ipc-metadata-list-summary-item")[:25]

    data = []
    for idx, movie in enumerate(movies, start=1):
        title = movie.select_one("h3.ipc-title__text")
        year = movie.select_one("span.cli-title-metadata-item")
        rating = movie.select_one("span.ipc-rating-star--rating")

        data.append({
            "Rank": idx,
            "Title": title.get_text(strip=True) if title else "N/A",
            "Year": year.get_text(strip=True) if year else "N/A",
            "Rating": rating.get_text(strip=True) if rating else "N/A"
        })

    # ✅ Always overwrite CSV with new fresh Top 25
    df = pd.DataFrame(data)
    df.to_csv(output_file, index=False, encoding="utf-8")
    print(f"✅IMDb Top 25 scraped and saved to {output_file}")

if __name__ == "__main__":
    scrape_imdb_top25()
