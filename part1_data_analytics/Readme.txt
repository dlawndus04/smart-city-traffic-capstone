# Part 1 - Data analytics

SQL, statistics and probability, and a Power BI dashboard on the Metro Interstate Traffic
Volume dataset (westbound I-94, Minneapolis-St Paul, Oct 2012 - Sep 2018, 48,204 hourly rows).

## Files
| File | Task |
| --- | --- |
| part1_sql.ipynb | Task 1: SQL analysis (SQLite, run from Python) |
| traffic.db | SQLite database created by the notebook |
| part1_statistics.ipynb | Tasks 2-3: descriptive statistics, correlation, probability |
| powerbi/traffic_dashboard.pbix and .pdf | Task 4: dashboard (to be added) |
| insights_report.pdf | Data analytics insights report (to be added) |

## How to run
Open the notebooks in Google Colab (or Jupyter) from this folder.
They read the raw data from ../data/Metro_Interstate_Traffic_Volume.csv.
Packages: pandas, matplotlib (sqlite3 is built into Python).

## Data quality findings
- 48,204 rows but only 40,575 distinct hours: some hours repeat with a different weather label.
- 10 temperatures of 0 K and one rain value of 9,831 mm in an hour are sensor errors.
- Holiday names appear only on the 00:00 row of each holiday.
- 2012 starts in October and the sensor recorded nothing from Aug 2014 to Jun 2015.

## Key findings
- Task 1.2: Most of the large year-on-year swings come from missing data, not real changes.
  Traffic per recorded hour stays between about 3,190 and 3,380 every year.
- Task 1.3: Holidays have 35-46% less traffic than normal weekdays in the same month,
  whatever the temperature.
- Task 2: Mean 3,260 vehicles per hour, median 3,380, standard deviation 1,987.
  Temperature and traffic are only weakly correlated (r = 0.13). Time of day affects both,
  so this is not causation.
- Task 3: P(congestion) = 0.147, P(clear) = 0.278, P(both) = 0.037 against 0.041 if independent,
  so the two are not independent. The clear-vs-cloudy odds ratio is 0.74, rising to 0.92
  in daytime only: time of day explains most of the gap.

## Notes
Congestion means more than 5,500 vehicles per hour. The coverage percentages use
8,760 hours per year.