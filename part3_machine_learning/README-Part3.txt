# Part 3 - Machine learning for the I-94 traffic data

Machine learning models built on the cleaned traffic features from Part 2: supervised and
unsupervised learning, deep learning with explainability, MLflow tracking, a recommendation
system, deployment and monitoring, and a responsible AI review.

**Accident data:** no real accident dataset was used. The classification task uses the brief's
proxy label: an hour is high risk when congestion is High or Severe AND the weather is a
thunderstorm, squall or snow, or visibility is poor (mist, fog, haze or smoke). It demonstrates
the workflow and does not predict real accidents.

## Folder structure
| File / folder | What it contains |
| --- | --- |
| task1_supervised.ipynb | Task 1: regression (linear regression vs random forest) and classification (logistic regression vs random forest) |
| task2_unsupervised.ipynb | Task 2: k-means clustering (k = 4) and association rules |
| task3_deep_learning.ipynb | Task 3: neural network for traffic prediction, explained with SHAP |
| task4_mlflow.ipynb | Tasks 4 and 6.1-6.2: MLflow experiment tracking and model versions |
| task5_recommendations.ipynb | Task 5: travel-time recommendation system |
| task6_deployment_monitoring.ipynb | Tasks 6.3-6.5: prediction API, monthly monitoring and alerts |
| task7_responsible_ai.ipynb | Task 7: coverage, fairness and sustainability analysis |
| models/ | Saved models: traffic_model.joblib, risk_model.joblib, traffic_nn.keras |
| mlflow/ | MLflow tracking database and logged models |
| recommendation_system/ | recommender.py and recommendations.csv |
| deployment/ | app.py, a FastAPI prediction API |
| monitoring/ | monitoring_report.csv and monitoring_dashboard.png |
| part3.log | Log written by all the notebooks |
| responsible_ai_report.pdf | Bias, fairness, governance and sustainability report |

Each notebook ends with my own interpretation of its results.

## How to run
Run Part 2's pipeline.py first: it creates ../data/traffic_features.csv.
Open the notebooks in order, task1 to task7, from this folder (they were run in Google Colab).
Extra packages: scikit-learn, tensorflow, shap, mlxtend, mlflow, fastapi, httpx.

## Key results
- Regression: random forest MAE 239 and R² 0.958, against linear regression MAE 803.
- Classification: random forest F1 0.926 (scores are high partly because the label is a proxy).
- Clustering: 4 groups (quiet night, busy daytime in fair weather, evening wind-down,
  busy daytime in bad weather).
- Association rules: time of day and day type drive congestion; weather adds little.
- Neural network: MAE about 290. SHAP shows time of day and weekday vs weekend matter most.
- MLflow: 3 registered versions; the depth-12 random forest is the champion.
- Monitoring: 9 PASS and 3 ALERT months, caused by holidays and snowstorms.

## Logging
All notebooks write to part3.log (time | level | module | message): INFO for milestones
(data loaded, model saved), WARNING for noteworthy events (monitoring alerts, rejected API
requests, recommendations based on few records).

## Responsible AI
responsible_ai_report.pdf reviews the limits of the data, the risks of the proxy label, the
uneven errors (about 2x higher on holidays and 2.3x in snow), the oversight the models would
need before real use, and the trade-off between compute and accuracy. Monitoring, human
review of alerts and retraining with more storm and holiday examples are the steps to
gradually make this system safer to use.