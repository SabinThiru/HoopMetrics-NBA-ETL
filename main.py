from src.extract import extract_all_data
from src.clean import clean_all_data
from src.load import load_all_data


def run_pipeline():
    print("Starting NBA Player Efficiency ETL Pipeline...")

    extract_all_data()
    clean_all_data()
    load_all_data()

    print("Pipeline completed successfully.")


if __name__ == "__main__":
    run_pipeline()