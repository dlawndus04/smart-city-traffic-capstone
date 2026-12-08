# Part 2 - Traffic data pipeline

A Python pipeline that cleans the Metro Interstate Traffic Volume dataset, adds features
for machine learning, saves charts of the main traffic patterns, and answers questions
through a command-line app.

## Files
| File | What it does |
| --- | --- |
| pipeline.py | Task 1: loads, checks and cleans the data, then calls the other two modules |
| feature_engineering.py | Task 2: adds time, cyclical, weather and scaled features plus the congestion target |
| visualizations.py | Task 3: draws and saves four charts in figures/ |
| cli_app/traffic_cli.py | Task 4: command-line app (lookup, peak, compare, best) |
| part2_walkthrough.ipynb | Runs everything step by step, with my interpretations |
| pipeline.log | Sample log from a normal run |
| report.pdf | Part 2 report |

## How to run
Needs Python 3 with pandas, numpy and matplotlib. Run every command from the part2_python folder:

    python pipeline.py              # clean the data, add features, save the charts
    python pipeline.py --debug      # the same, plus DEBUG messages
    python cli_app/traffic_cli.py lookup --date "2017-06-15 08:00"
    python cli_app/traffic_cli.py peak --day-type weekday
    python cli_app/traffic_cli.py compare
    python cli_app/traffic_cli.py best --day-type weekday --start 6 --end 10

Outputs: ../data/traffic_clean.csv, ../data/traffic_features.csv, figures/, pipeline.log.

## Logging
- pipeline.py writes to the screen and to pipeline.log (a fresh file on each run).
  The CLI app writes everything to cli_app/cli_app.log and shows only errors on screen.
- Only the entry scripts configure logging; every module uses logging.getLogger(__name__).
- Format: time | level | module | message
- Levels:
  - DEBUG: values calculated along the way (monthly medians, quartile thresholds). Only with --debug.
  - INFO: milestones (file loaded, schema checked, file saved, figure saved, CLI command used).
  - WARNING: rows dropped, changed or imputed, always with the count and the reason.
  - ERROR: problems that stop the run (missing file, missing columns, invalid CLI input).

## Cleaning decisions
- Standardised 1,730 weather descriptions to lower case.
- Removed 17 exact duplicate rows.
- Kept one row per hour: removed 7,612 rows that repeated an hour (first weather label kept).
- Copied holiday names from the 00:00 row to the rest of the day (1,150 rows).
- Set 10 temperatures of 0 K and one rain value of 9,831 mm to missing, then filled them
  with the median of the same month.
- Result: 40,575 rows.

## Features and target
Time features, cyclical sin/cos encoding of hour and day, weather flags and one-hot weather
types, and scaled temperature and cloud cover (37 columns in total).
congestion_category uses the quartiles of traffic volume: Low <= 1,248, Medium <= 3,427,
High <= 4,952, Severe above that. is_congested marks hours above 5,500.

## Limitations
For repeated hours the first weather label is kept. The 2014-2015 sensor gap is not filled.