"""
Part 2 - Task 2: turn the clean data into features a machine learning model can use.
"""
import logging

import numpy as np
import pandas as pd

logger = logging.getLogger(__name__)


def add_features(df):
    df = df.copy()
    logger.info(f"Before feature engineering: {df.shape[0]} rows and {df.shape[1]} columns")

    # Time features
    df["hour"] = df["date_time"].dt.hour
    df["day_of_week"] = df["date_time"].dt.dayofweek          # 0 = Monday ... 6 = Sunday
    df["month"] = df["date_time"].dt.month
    df["is_weekend"] = (df["day_of_week"] >= 5).astype(int)
    df["is_holiday"] = (df["holiday"] != "None").astype(int)

    # Cyclical encoding: places the hours on a circle, so 23:00 sits next to 00:00
    df["hour_sin"] = np.sin(2 * np.pi * df["hour"] / 24)
    df["hour_cos"] = np.cos(2 * np.pi * df["hour"] / 24)
    df["day_sin"] = np.sin(2 * np.pi * df["day_of_week"] / 7)
    df["day_cos"] = np.cos(2 * np.pi * df["day_of_week"] / 7)

    # Weather features
    df["temp_c"] = df["temp"] - 273.15
    df["is_rain"] = df["weather_main"].isin(["Rain", "Drizzle", "Thunderstorm"]).astype(int)
    df["is_snow"] = (df["weather_main"] == "Snow").astype(int)
    df["is_low_visibility"] = df["weather_main"].isin(["Mist", "Fog", "Haze", "Smoke"]).astype(int)
    weather_columns = pd.get_dummies(df["weather_main"], prefix="weather", dtype=int)
    df = pd.concat([df, weather_columns], axis=1)

    # Scaled versions of two continuous variables
    temp_mean = df["temp_c"].mean()
    temp_std = df["temp_c"].std()
    logger.debug(f"temp_c mean = {temp_mean:.2f}, standard deviation = {temp_std:.2f}")
    df["temp_scaled"] = (df["temp_c"] - temp_mean) / temp_std      # z-score: mean 0, std 1
    df["clouds_scaled"] = df["clouds_all"] / 100                    # 0-100 % becomes 0-1

    # Target: a congestion category from the quartiles of traffic volume (as in the brief)
    q1, q2, q3 = df["traffic_volume"].quantile([0.25, 0.5, 0.75])
    logger.debug(f"Congestion thresholds: Q1 = {q1}, median = {q2}, Q3 = {q3}")

    def bucket(volume):
        if volume <= q1:
            return "Low"
        elif volume <= q2:
            return "Medium"
        elif volume <= q3:
            return "High"
        return "Severe"

    df["congestion_category"] = df["traffic_volume"].apply(bucket)
    df["is_congested"] = (df["traffic_volume"] > 5500).astype(int)   # Part 1's definition

    logger.info(f"After feature engineering: {df.shape[0]} rows and {df.shape[1]} columns")
    return df
