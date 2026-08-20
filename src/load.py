import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL


CLEAN_DATA_DIR = Path("data/clean")


def get_database_engine():
    load_dotenv()

    db_user = os.getenv("DB_USER")
    db_password = os.getenv("DB_PASSWORD")
    db_host = os.getenv("DB_HOST")
    db_port = os.getenv("DB_PORT")
    db_name = os.getenv("DB_NAME")

    database_url = URL.create(
        drivername="mysql+pymysql",
        username=db_user,
        password=db_password,
        host=db_host,
        port=int(db_port),
        database=db_name
    )

    engine = create_engine(database_url)

    return engine


def clear_existing_data(engine):
    with engine.begin() as connection:
        connection.execute(text("DELETE FROM player_per_game_stats;"))
        connection.execute(text("DELETE FROM player_advanced_stats;"))

    print("Cleared existing table data.")


def load_player_per_game_stats(engine, season: int):
    file_path = CLEAN_DATA_DIR / f"clean_player_per_game_{season}.csv"

    df = pd.read_csv(file_path)

    df.to_sql(
        name="player_per_game_stats",
        con=engine,
        if_exists="append",
        index=False
    )

    print(f"Loaded per-game stats for {season}")


def load_player_advanced_stats(engine, season: int):
    file_path = CLEAN_DATA_DIR / f"clean_player_advanced_{season}.csv"

    df = pd.read_csv(file_path)

    df.to_sql(
        name="player_advanced_stats",
        con=engine,
        if_exists="append",
        index=False
    )

    print(f"Loaded advanced stats for {season}")


def load_all_data():
    engine = get_database_engine()

    clear_existing_data(engine)

    seasons = [2022, 2023, 2024, 2025]

    for season in seasons:
        load_player_per_game_stats(engine, season)
        load_player_advanced_stats(engine, season)


if __name__ == "__main__":
    load_all_data()