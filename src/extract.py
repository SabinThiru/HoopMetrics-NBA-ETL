import time
from pathlib import Path
from io import StringIO

import pandas as pd
import requests


RAW_DATA_DIR = Path("data/raw")
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def read_basketball_reference_table(url: str) -> pd.DataFrame:
    response = requests.get(url, headers=HEADERS)

    if response.status_code != 200:
        raise Exception(f"Failed to fetch data. Status code: {response.status_code}")

    tables = pd.read_html(StringIO(response.text))

    return tables[0]


def extract_player_per_game(season: int) -> pd.DataFrame:
    url = f"https://www.basketball-reference.com/leagues/NBA_{season}_per_game.html"

    print(f"Extracting per-game stats for {season}...")

    df = read_basketball_reference_table(url)

    # Basketball-Reference sometimes repeats the header row inside the table
    df = df[df["Rk"] != "Rk"]

    df["season"] = season

    output_path = RAW_DATA_DIR / f"player_per_game_{season}.csv"
    df.to_csv(output_path, index=False)

    print(f"Saved raw per-game file: {output_path}")

    time.sleep(5)

    return df


def extract_player_advanced(season: int) -> pd.DataFrame:
    url = f"https://www.basketball-reference.com/leagues/NBA_{season}_advanced.html"

    print(f"Extracting advanced stats for {season}...")

    df = read_basketball_reference_table(url)

    df = df[df["Rk"] != "Rk"]

    df["season"] = season

    output_path = RAW_DATA_DIR / f"player_advanced_{season}.csv"
    df.to_csv(output_path, index=False)

    print(f"Saved raw advanced file: {output_path}")

    time.sleep(5)

    return df


def extract_all_data():
    seasons = [2022, 2023, 2024, 2025]

    for season in seasons:
        extract_player_per_game(season)
        extract_player_advanced(season)


if __name__ == "__main__":
    extract_all_data()