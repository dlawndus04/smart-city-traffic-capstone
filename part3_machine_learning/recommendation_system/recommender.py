"""
Part 3 - Task 5: recommends quieter travel times from the historical traffic data.
"""
import logging

logger = logging.getLogger(__name__)

MIN_HOURS = 20     # fewer records than this per hour slot makes an average unreliable


def recommend(df, day_type, start, end, weather=None):
    # 1. Keep only the matching day type, weather and time window
    if day_type == "weekend":
        data = df[df["is_weekend"] == 1]
    else:
        data = df[df["is_weekend"] == 0]
    if weather is not None:
        data = data[data["weather_main"] == weather]
    window = data[(data["hour"] >= start) & (data["hour"] < end)]

    # 2. Average traffic for each hour in the window, quietest first
    averages = window.groupby("hour")["traffic_volume"].mean().sort_values()
    counts = window.groupby("hour")["traffic_volume"].count()
    if counts.min() < MIN_HOURS:
        logger.warning(f"Only {counts.min()} records for some hours ({day_type}, {weather}): treat with caution")

    # 3. Turn the numbers into a sentence
    best_hour = averages.index[0]
    best_volume = averages.iloc[0]
    worst_hour = averages.index[-1]
    worst_volume = averages.iloc[-1]
    saving = 1 - best_volume / worst_volume
    if weather is None:
        weather_text = ""
    else:
        weather_text = f" in {weather.lower()}"
    logger.info(f"Recommendation for {day_type} {start}-{end} {weather}: {best_hour}:00")
    return (f"For a {day_type} journey between {start:02d}:00 and {end:02d}:00{weather_text}, consider travelling "
            f"between {best_hour:02d}:00 and {best_hour + 1:02d}:00, when traffic is typically about "
            f"{best_volume:,.0f} vehicles per hour, {saving:.0%} lighter than at {worst_hour:02d}:00.")
