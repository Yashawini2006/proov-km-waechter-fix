# KM-Waechter breakdown-risk analysis
#
# The strongest breakdown indicators are the historical usage factors that
# differ most between cars that broke down and those that did not.
# These factors are used to create a simple 0-100 risk score so higher-risk
# cars can be prioritized for maintenance.

import pandas as pd


df = pd.read_csv("fleet_history.csv")

target = "broke_down"
numeric_columns = [
    column
    for column in df.select_dtypes(include="number").columns
    if column != target
]

broken_down = df[df[target] == 1]
did_not_break_down = df[df[target] == 0]

print("BREAKDOWN-RISK ANALYSIS")
print("=" * 60)

print(f"Cars that broke down: {len(broken_down)}")
print(f"Cars that did not break down: {len(did_not_break_down)}")
print()

print("GROUP COMPARISON")
print("-" * 60)

comparison = []

for column in numeric_columns:
    broken_mean = broken_down[column].mean()
    healthy_mean = did_not_break_down[column].mean()

    difference = broken_mean - healthy_mean

    if healthy_mean != 0:
        difference_percent = abs(difference / healthy_mean) * 100
    else:
        difference_percent = 0

    comparison.append(
        {
            "column": column,
            "broken_down_mean": broken_mean,
            "did_not_break_down_mean": healthy_mean,
            "difference_percent": difference_percent,
        }
    )

comparison_df = pd.DataFrame(comparison)
comparison_df = comparison_df.sort_values(
    "difference_percent", ascending=False
)

print(comparison_df.to_string(index=False))
print()

# Use the columns with the largest group differences.
risk_factors = comparison_df.head(3)["column"].tolist()

print("FACTORS USED FOR RISK SCORE")
print("-" * 60)

for factor in risk_factors:
    print(f"- {factor}")

print()

# Normalize each selected factor between 0 and 100.
# Higher values indicate greater risk for that factor.
risk_components = []

for column in risk_factors:
    minimum = df[column].min()
    maximum = df[column].max()

    if maximum == minimum:
        component = pd.Series(0.0, index=df.index)
    else:
        component = (
            (df[column] - minimum)
            / (maximum - minimum)
            * 100
        )

    risk_components.append(component)

df["risk_score"] = sum(risk_components) / len(risk_components)

df["risk_score"] = df["risk_score"].round(1)

ranked = df.sort_values("risk_score", ascending=False)

print("CARS RANKED BY BREAKDOWN RISK")
print("-" * 60)

print(
    ranked[
        ["car_id", *risk_factors, "risk_score", "broke_down"]
    ].to_string(index=False)
)