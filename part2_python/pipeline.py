"""
Part 2 - Task 1: the data pipeline.

Loads the raw traffic CSV, checks it, cleans it, adds features and draws the charts.
Run it from the part2_python folder:
    python pipeline.py            normal run
    python pipeline.py --debug    also shows the DEBUG messages
"""
import logging
import sys

import numpy as np
import pandas as pd

import feature_engineering
import visualizations

logger = logging.getLogger(__name__)

RAW_FILE = "../data/Metro_Interstate_Traffic_Volume.csv"
CLEAN_FILE = "../data/traffic_clean.csv"
FEATURES_FILE = "../data/traffic_features.csv"

EXPECTED_COLUMNS = ["holiday", "temp", "rain_1h", "snow_1h", "clouds_all",
                    "weather_main", "weather_description", "date_time", "traffic_volume"]


def setup_logging(debug):
    # Only the script you run decides where messages go: the screen and pipeline.log
    if debug:
        level = logging.DEBUG
    else:
        level = logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)s | %(module)s | %(message)s",
        handlers=[logging.StreamHandler(), logging.FileHandler("pipeline.log", mode="w")],
    )
    # Keep the chart library's own messages out of our log
    logging.getLogger("matplotlib").setLevel(logging.WARNING)
    logging.getLogger("PIL").setLevel(logging.WARNING)


def load_data(path):
    try:
        # keep_default_na=False keeps the word "None" in the holiday column as text
        df = pd.read_csv(path, keep_default_na=False)
    except FileNotFoundError:
        logger.error(f"Could not find the file {path}", exc_info=True)
        sys.exit(1)
    except pd.errors.ParserError:
        logger.error(f"{path} is not a valid CSV file", exc_info=True)
        sys.exit(1)
    logger.info(f"Loaded {path}: {df.shape[0]} rows and {df.shape[1]} columns")
    return df


def check_columns(df):
    missing = []
    for column in EXPECTED_COLUMNS:
        if column not in df.columns:
            missing.append(column)
    if missing:
        logger.error(f"The data is missing these columns: {missing}")
        sys.exit(1)
    logger.info(f"Schema check passed: all {len(EXPECTED_COLUMNS)} expected columns are present")


def standardise_text(df):
    before = df["weather_description"].copy()
    df["weather_description"] = df["weather_description"].str.strip().str.lower()
    changed = (before != df["weather_description"]).sum()
    if changed > 0:
        logger.warning(f"Standardised {changed} weather_description values to lower case "
                       "(e.g. 'Sky is Clear' became 'sky is clear')")
    return df


def parse_dates(df):
    df["date_time"] = pd.to_datetime(df["date_time"], format="%Y-%m-%d %H:%M:%S", errors="coerce")
    bad = df["date_time"].isna().sum()
    if bad > 0:
        df = df.dropna(subset=["date_time"])
        logger.warning(f"Dropped {bad} rows whose date_time could not be read")
    logger.info(f"Parsed date_time: from {df['date_time'].min()} to {df['date_time'].max()}")
    return df


def remove_exact_duplicates(df):
    before = len(df)
    df = df.drop_duplicates()
    logger.warning(f"Dropped {before - len(df)} exact duplicate rows (every column identical)")
    return df


def remove_repeated_hours(df):
    # Some hours appear several times with different weather labels. Keep the first row of each hour.
    before = len(df)
    df = df.drop_duplicates(subset="date_time", keep="first")
    logger.warning(f"Dropped {before - len(df)} rows that repeated an hour "
                   "(kept the first weather label of each hour)")
    return df


def fill_holiday_names(df):
    # The raw data writes the holiday name only on the 00:00 row. Copy it to every hour of that day.
    df["date"] = df["date_time"].dt.date
    holiday_rows = df[df["holiday"] != "None"]
    changed = 0
    for _, row in holiday_rows.iterrows():
        same_day = (df["date"] == row["date"]) & (df["holiday"] == "None")
        changed = changed + same_day.sum()
        df.loc[same_day, "holiday"] = row["holiday"]
    df = df.drop(columns="date")
    logger.warning(f"Copied holiday names to {changed} more rows ({len(holiday_rows)} holiday dates)")
    return df


def fix_impossible_values(df):
    # 0 Kelvin is absolute zero, and over 300 mm of rain in one hour is physically impossible
    bad_temp = df["temp"] == 0
    df.loc[bad_temp, "temp"] = np.nan
    logger.warning(f"Found {bad_temp.sum()} temperatures of 0 K: set to missing, to be imputed")

    bad_rain = df["rain_1h"] > 300
    df.loc[bad_rain, "rain_1h"] = np.nan
    logger.warning(f"Found {bad_rain.sum()} rain values above 300 mm: set to missing, to be imputed")
    return df


def impute_by_month(df):
    # Fill each missing value with the median of the same month (e.g. January 2014),
    # not with one average for the whole dataset
    df["year_month"] = df["date_time"].dt.strftime("%Y-%m")
    for column in ["temp", "rain_1h"]:
        missing = df[column].isna()
        for month in df.loc[missing, "year_month"].unique():
            in_month = df["year_month"] == month
            median = df.loc[in_month, column].median()
            df.loc[missing & in_month, column] = median
            logger.debug(f"{column}: filled the gaps in {month} with its median, {median:.2f}")
        logger.warning(f"Imputed {missing.sum()} missing {column} values with the median of the same month")
    df = df.drop(columns="year_month")
    return df


def save_csv(df, path):
    df.to_csv(path, index=False)
    logger.info(f"Saved {path}: {df.shape[0]} rows and {df.shape[1]} columns")


def main():
    setup_logging(debug="--debug" in sys.argv)
    logger.info("Pipeline started")

    df = load_data(RAW_FILE)
    check_columns(df)

    df = standardise_text(df)
    df = parse_dates(df)
    df = remove_exact_duplicates(df)
    df = remove_repeated_hours(df)
    df = fill_holiday_names(df)
    df = fix_impossible_values(df)
    df = impute_by_month(df)
    save_csv(df, CLEAN_FILE)

    features = feature_engineering.add_features(df)
    save_csv(features, FEATURES_FILE)

    visualizations.make_all_figures(features)
    logger.info("Pipeline finished")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        logger.error("The pipeline stopped because of an unexpected error", exc_info=True)
        sys.exit(1)
