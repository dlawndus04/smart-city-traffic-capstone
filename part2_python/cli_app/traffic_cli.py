"""
Part 2 - Task 4: a small command-line app for asking questions about the traffic data.

Run the pipeline first, then from the part2_python folder:
    python cli_app/traffic_cli.py lookup --date "2017-06-15 08:00"
    python cli_app/traffic_cli.py peak --day-type weekday
    python cli_app/traffic_cli.py compare
    python cli_app/traffic_cli.py best --day-type weekday --start 6 --end 10
"""
import argparse
import logging
import sys

import pandas as pd

logger = logging.getLogger(__name__)

DATA_FILE = "../data/traffic_features.csv"


def setup_logging():
    # Everything goes to cli_app.log; only errors also appear on screen, so the answers stay clean
    screen = logging.StreamHandler()
    screen.setLevel(logging.ERROR)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(module)s | %(message)s",
        handlers=[logging.FileHandler("cli_app/cli_app.log"), screen],
    )


def load_data():
    try:
        df = pd.read_csv(DATA_FILE, parse_dates=["date_time"], keep_default_na=False)
    except FileNotFoundError:
        logger.error(f"Could not find {DATA_FILE}. Run pipeline.py first.")
        sys.exit(1)
    return df


def filter_day_type(df, day_type):
    if day_type == "weekday":
        return df[df["is_weekend"] == 0]
    return df[df["is_weekend"] == 1]


def lookup(df, date_text):
    try:
        when = pd.to_datetime(date_text, format="%Y-%m-%d %H:%M")
    except ValueError:
        logger.error(f"Invalid date '{date_text}'. Use the format YYYY-MM-DD HH:MM, e.g. 2017-06-15 08:00")
        sys.exit(2)

    match = df[df["date_time"] == when]
    if len(match) == 0:
        print(f"No data recorded for {date_text}")
        return
    row = match.iloc[0]
    print(f"Traffic on {date_text}")
    print(f"  Vehicles in the hour: {row['traffic_volume']:,}")
    print(f"  Congestion level:     {row['congestion_category']}")
    print(f"  Weather:              {row['weather_main']} ({row['weather_description']})")
    print(f"  Temperature:          {row['temp_c']:.1f} C")


def peak_hours(df, day_type):
    averages = filter_day_type(df, day_type).groupby("hour")["traffic_volume"].mean()
    busiest = averages.sort_values(ascending=False).head(5)
    print(f"Busiest hours on {day_type}s:")
    for hour, volume in busiest.items():
        print(f"  {hour:02d}:00  {volume:,.0f} vehicles on average")


def compare(df):
    weekday = filter_day_type(df, "weekday")["traffic_volume"].mean()
    weekend = filter_day_type(df, "weekend")["traffic_volume"].mean()
    print("Average traffic per hour")
    print(f"  Weekdays: {weekday:,.0f}")
    print(f"  Weekends: {weekend:,.0f}")
    print(f"  Weekdays are {weekday / weekend - 1:.0%} busier")


def best_time(df, day_type, start, end):
    if start < 0 or end > 24 or start >= end:
        logger.error(f"Invalid time window {start} to {end}. Use hours from 0 to 24, with start before end.")
        sys.exit(2)
    window = filter_day_type(df, day_type)
    window = window[(window["hour"] >= start) & (window["hour"] < end)]
    averages = window.groupby("hour")["traffic_volume"].mean().sort_values()
    best_hour = averages.index[0]
    print(f"Quietest hour on {day_type}s between {start:02d}:00 and {end:02d}:00:")
    print(f"  {best_hour:02d}:00, with {averages.iloc[0]:,.0f} vehicles on average")


def main():
    setup_logging()
    parser = argparse.ArgumentParser(description="Ask questions about the I-94 traffic data")
    parser.add_argument("command", choices=["lookup", "peak", "compare", "best"])
    parser.add_argument("--date", help='date and hour for lookup, e.g. "2017-06-15 08:00"')
    parser.add_argument("--day-type", default="weekday", choices=["weekday", "weekend"])
    parser.add_argument("--start", type=int, default=6, help="first hour for best, e.g. 6")
    parser.add_argument("--end", type=int, default=10, help="last hour for best, e.g. 10")
    args = parser.parse_args()
    logger.info(f"Command '{args.command}' with arguments {vars(args)}")

    df = load_data()
    if args.command == "lookup":
        if args.date is None:
            logger.error('lookup needs a date, e.g. --date "2017-06-15 08:00"')
            sys.exit(2)
        lookup(df, args.date)
    elif args.command == "peak":
        peak_hours(df, args.day_type)
    elif args.command == "compare":
        compare(df)
    elif args.command == "best":
        best_time(df, args.day_type, args.start, args.end)


if __name__ == "__main__":
    main()
