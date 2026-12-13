# Smart City Traffic Intelligence

NUS SoC AMLDS capstone project by Joo Yeon Lim.

Analysis of hourly traffic on interstate I-94 (westbound, Minneapolis-St Paul) to understand
what drives congestion and to build models that predict it, from SQL and dashboards to a
logged Python pipeline, machine learning, deployment and monitoring.

## Data
UCI Metro Interstate Traffic Volume dataset: 48,204 hourly rows from October 2012 to
September 2018, with traffic volume, weather, temperature and holidays (CC BY 4.0).
Raw file: data/Metro_Interstate_Traffic_Volume.csv

**Accident data:** The risk classification in Part 3 uses
the brief's proxy label (High/Severe congestion AND severe weather or poor visibility).

## Repository structure
| Folder / file | Contents |
| --- | --- |
| data/ | Raw CSV, plus traffic_clean.csv and traffic_features.csv created by Part 2 |
| part1_data_analytics/ | SQL and statistics notebooks, Power BI dashboard, insights report |
| part2_python/ | Data pipeline, feature engineering, charts, command-line app, report |
| part3_machine_learning/ | Seven ML notebooks, saved models, MLflow, recommender, API, monitoring, responsible AI report |
| final_capstone_report.pdf | Final report covering all three parts |

Each part has its own README with details, how to run it and key results.

## How to run
1. Part 1: open the notebooks in part1_data_analytics/ in Google Colab or Jupyter;
   open powerbi/traffic_dashboard.pbix in Power BI Desktop.
2. Part 2: from part2_python/, run `python pipeline.py` (creates the cleaned and feature files),
   then try `python cli_app/traffic_cli.py peak --day-type weekday`.
3. Part 3: run the notebooks in part3_machine_learning/ in order, task1 to task7.

Main packages: pandas, numpy, matplotlib, scikit-learn, tensorflow, shap, mlxtend, mlflow,
fastapi, httpx.

## Key results
- Time of day and weekday vs weekend drive traffic far more than weather: weekday peaks around
  07:00 (~6,060 vehicles/hour) and 16:00 (~6,240); holidays have 35-46% less traffic.
- Temperature is only weakly related to traffic (r = 0.13); snow is the only weather that
  clearly lowers traffic.
- Random forest predicts hourly traffic with MAE 239 (R² 0.958), against 803 for linear regression.
- K-means found 4 interpretable traffic conditions; association rules confirm time of day drives
  congestion.
- MLflow tracks 5 runs over 2 experiments, with a registered champion model.
- Monitoring of the test year: 9 PASS and 3 ALERT months, caused by holidays and snowstorms.
- Errors are about 2x higher on holidays and 2.3x in snow (see responsible_ai_report.pdf).

## Disclosure of AI Usage in the project
This project has been planned, executed and analyzed by Joo Yeon while there were usage of Claude in the process of coding.
However, reports, analysis remarks, dashboards and insights were manually done.