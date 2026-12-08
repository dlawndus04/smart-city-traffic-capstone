"""
Part 2 - Task 3: charts that show the main traffic patterns.
"""
import logging
import os

import matplotlib.pyplot as plt

logger = logging.getLogger(__name__)

FIGURE_FOLDER = "figures"
BLUE = "#257de0"
ORANGE = "#f47230"


def save_figure(fig, file_name):
    os.makedirs(FIGURE_FOLDER, exist_ok=True)
    path = os.path.join(FIGURE_FOLDER, file_name)
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    logger.info(f"Saved figure: {path}")


def plot_hourly_profile(df):
    weekdays = df[df["is_weekend"] == 0].groupby("hour")["traffic_volume"].mean()
    weekends = df[df["is_weekend"] == 1].groupby("hour")["traffic_volume"].mean()

    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(weekdays.index, weekdays.values, color=BLUE, label="Weekdays")
    ax.plot(weekends.index, weekends.values, color=ORANGE, label="Weekends")
    ax.axhline(5500, color="grey", linestyle="--", linewidth=1, label="Congested (over 5,500)")
    ax.set_title("Average traffic by hour of day")
    ax.set_xlabel("Hour of day")
    ax.set_ylabel("Vehicles per hour")
    ax.set_xticks(range(0, 24, 2))
    ax.legend()
    save_figure(fig, "fig1_hourly_profile.png")


def plot_day_of_week(df):
    averages = df.groupby("day_of_week")["traffic_volume"].mean()
    day_names = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.bar(day_names, averages.values, color=BLUE)
    ax.set_title("Average traffic by day of the week")
    ax.set_ylabel("Vehicles per hour")
    save_figure(fig, "fig2_day_of_week.png")


def plot_weather(df):
    # Compare weather types on weekday daytime hours only, so time of day doesn't distort the result
    daytime = df[(df["is_weekend"] == 0) & (df["hour"] >= 7) & (df["hour"] <= 18)]
    averages = daytime.groupby("weather_main")["traffic_volume"].mean().sort_values()

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.barh(averages.index, averages.values, color=BLUE)
    ax.set_title("Average weekday daytime traffic by weather (07:00-18:59)")
    ax.set_xlabel("Vehicles per hour")
    save_figure(fig, "fig3_weather.png")


def plot_distribution(df):
    q1, q2, q3 = df["traffic_volume"].quantile([0.25, 0.5, 0.75])

    fig, ax = plt.subplots(figsize=(9, 4))
    ax.hist(df["traffic_volume"], bins=50, color=BLUE)
    for value in [q1, q2, q3]:
        ax.axvline(value, color="black", linestyle="--", linewidth=1)
    ax.set_title("Distribution of hourly traffic (dashed lines = quartiles used for the congestion levels)")
    ax.set_xlabel("Vehicles per hour")
    ax.set_ylabel("Number of hours")
    save_figure(fig, "fig4_distribution.png")


def make_all_figures(df):
    plot_hourly_profile(df)
    plot_day_of_week(df)
    plot_weather(df)
    plot_distribution(df)
    logger.info(f"All charts saved in the {FIGURE_FOLDER} folder")
