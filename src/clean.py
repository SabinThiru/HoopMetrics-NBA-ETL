from pathlib import Path

import pandas as pd


RAW_DATA_DIR = Path("data/raw")
CLEAN_DATA_DIR = Path("data/clean")
CLEAN_DATA_DIR.mkdir(parents=True, exist_ok=True)


def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace("%", "_pct", regex=False)
        .str.replace("+", "_plus", regex=False)
        .str.replace("-", "_", regex=False)
        .str.replace("/", "_per_", regex=False)
        .str.replace(" ", "_", regex=False)
    )

    return df


def convert_numeric_columns(df: pd.DataFrame, text_columns: list) -> pd.DataFrame:
    for column in df.columns:
        if column not in text_columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

    return df


def clean_player_per_game(season: int) -> pd.DataFrame:
    file_path = RAW_DATA_DIR / f"player_per_game_{season}.csv"

    df = pd.read_csv(file_path)
    df = clean_column_names(df)

    df = df.rename(columns={
        "player": "player_name",
        "tm": "team",
        "pos": "position",
        "g": "games_played",
        "gs": "games_started",
        "mp": "minutes_per_game",
        "pts": "points_per_game",
        "trb": "rebounds_per_game",
        "ast": "assists_per_game",
        "stl": "steals_per_game",
        "blk": "blocks_per_game",
        "tov": "turnovers_per_game",
        "fg_pct": "field_goal_pct",
        "3p_pct": "three_point_pct",
        "ft_pct": "free_throw_pct"
    })

    selected_columns = [
        "season",
        "player_name",
        "age",
        "team",
        "position",
        "games_played",
        "games_started",
        "minutes_per_game",
        "points_per_game",
        "rebounds_per_game",
        "assists_per_game",
        "steals_per_game",
        "blocks_per_game",
        "turnovers_per_game",
        "field_goal_pct",
        "three_point_pct",
        "free_throw_pct"
    ]

    df = df[selected_columns]

    df = convert_numeric_columns(
        df,
        text_columns=["player_name", "team", "position"]
    )

    df = df.drop_duplicates()

    output_path = CLEAN_DATA_DIR / f"clean_player_per_game_{season}.csv"
    df.to_csv(output_path, index=False)

    print(f"Saved clean per-game file: {output_path}")

    return df


def clean_player_advanced(season: int) -> pd.DataFrame:
    file_path = RAW_DATA_DIR / f"player_advanced_{season}.csv"

    df = pd.read_csv(file_path)
    df = clean_column_names(df)

    df = df.rename(columns={
        "player": "player_name",
        "tm": "team",
        "per": "player_efficiency_rating",
        "ts_pct": "true_shooting_pct",
        "usg_pct": "usage_pct",
        "ws": "win_shares",
        "bpm": "box_plus_minus",
        "vorp": "value_over_replacement"
    })

    selected_columns = [
        "season",
        "player_name",
        "team",
        "player_efficiency_rating",
        "true_shooting_pct",
        "usage_pct",
        "win_shares",
        "box_plus_minus",
        "value_over_replacement"
    ]

    df = df[selected_columns]

    df = convert_numeric_columns(
        df,
        text_columns=["player_name", "team"]
    )

    df = df.drop_duplicates()

    output_path = CLEAN_DATA_DIR / f"clean_player_advanced_{season}.csv"
    df.to_csv(output_path, index=False)

    print(f"Saved clean advanced file: {output_path}")

    return df


def clean_all_data():
    seasons = [2022, 2023, 2024, 2025]

    for season in seasons:
        clean_player_per_game(season)
        clean_player_advanced(season)


if __name__ == "__main__":
    clean_all_data()