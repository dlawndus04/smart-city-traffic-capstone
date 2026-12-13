# Part 1 - Data analytics

SQL, statistics and probability, and a Power BI dashboard on the Metro Interstate Traffic
Volume dataset (westbound I-94, Minneapolis-St Paul, Oct 2012 - Sep 2018, 48,204 hourly rows).

## Files
| File | Task |
| --- | --- |
| part1_sql.ipynb | Task 1: SQL analysis (SQLite, run from Python) |
| traffic.db | SQLite database created by the notebook |
| part1_statistics.ipynb | Tasks 2-3: descriptive statistics, correlation, probability |
| powerbi/traffic_dashboard.pbix | Task 4: Power BI dashboard (open in Power BI Desktop) |
| powerbi/traffic_dashboard.pdf | Task 4: PDF export of the dashboard |
| insights_report.pdf | Data analytics insights report (2 pages) |

## How to run
Open the notebooks in Google Colab (or Jupyter) from this folder.
They read the raw data from ../data/Metro_Interstate_Traffic_Volume.csv.
Packages: pandas, matplotlib (sqlite3 is built into Python).
To open the dashboard, use Power BI Desktop. If the data source cannot be found, go to
Home > Transform data > Data source settings > Change Source and select the CSV in ../data.

## Data quality findings
- 48,204 rows but only 40,575 distinct hours: some hours repeat with a different weather label.
- 17 exact duplicate rows.
- 10 temperatures of 0 K and one rain value of 9,831 mm in an hour are sensor errors.
- Holiday names appear only on the 00:00 row of each holiday.
- 2012 starts in October and the sensor recorded nothing from Aug 2014 to Jun 2015.

## Power BI dashboard
Data prepared in Power Query: data types checked, 17 duplicate rows removed, impossible values
set to blank, and Hour, Temperature_C and Traffic_Category columns added
(Low < 4,500, Medium 4,500-5,500, High > 5,500 vehicles per hour).
Visuals: daily traffic 2015-2017, average traffic by hour, average traffic by weather and
temperature vs traffic, with filters for hour, weather and traffic category, and cards for
hours analysed (40,575), average traffic (3,260) and average temperature (8.1 C).

## Key findings
- Task 1.2: Most of the large year-on-year swings come from missing data, not real changes.
  Traffic per recorded hour stays between about 3,200 and 3,400 every year.
- Task 1.3: Holidays have 35-46% less traffic than normal weekdays in the same month,
  whatever the temperature.
- Task 2: Mean 3,260 vehicles per hour, median 3,380, standard deviation 1,987.
  Temperature and traffic are only weakly correlated (r = 0.13); time of day affects both,
  so this is not causation.
- Task 3: P(congestion) = 0.147, P(clear) = 0.278, P(both) = 0.037 against 0.041 if independent.
  The clear-vs-cloudy odds ratio is 0.74, rising to 0.92 in daytime: time of day explains
  most of the gap.
- Dashboard: time of day matters most (peaks around 07:00 and 16:00). Weather averages mix
  day and night, and rare weather such as squall (4 records) is not reliable.

See insights_report.pdf for the full discussion and recommendations.

## Notes
Congestion means more than 5,500 vehicles per hour. The coverage percentages use
8,760 hours per year.