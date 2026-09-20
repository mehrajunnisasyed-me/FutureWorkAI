import pandas as pd
from sklearn.ensemble import RandomForestRegressor

# Sample training data
data = {
    "repetitive_tasks": [90, 80, 70, 30, 20, 60, 40, 85, 50, 25],
    "digital_tasks": [95, 90, 85, 70, 60, 80, 75, 95, 65, 50],
    "creativity_required": [10, 20, 30, 80, 90, 40, 70, 15, 60, 85],
    "human_interaction": [10, 20, 30, 70, 80, 50, 75, 15, 60, 90],
    "decision_making": [15, 25, 35, 80, 90, 45, 75, 20, 65, 85],
    "automation_risk": [90, 82, 72, 30, 18, 60, 28, 85, 48, 15]
}

df = pd.DataFrame(data)

X = df.drop("automation_risk", axis=1)
y = df["automation_risk"]

# Train ML model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)


def predict_automation_risk(
    repetitive_tasks,
    digital_tasks,
    creativity_required,
    human_interaction,
    decision_making
):
    input_data = [[
        repetitive_tasks,
        digital_tasks,
        creativity_required,
        human_interaction,
        decision_making
    ]]

    prediction = model.predict(input_data)[0]

    # Keep result between 0 and 100
    prediction = max(0, min(100, prediction))

    return round(prediction, 1)


def get_risk_level(risk):
    if risk >= 70:
        return "High"
    elif risk >= 40:
        return "Medium"
    else:
        return "Low"