from sklearn.linear_model import LinearRegression
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df = pd.read_csv("master_df.csv")

threshold = 4.5
summary_rows = []

trend_df = (
    df.groupby(["machine_name", "month"])
    .agg({"rms_velocity": "mean"})
    .reset_index()
)

for machine in trend_df["machine_name"].unique():

    machine_df = trend_df[trend_df["machine_name"] == machine]

    X = np.arange(len(machine_df)).reshape(-1, 1)
    y = machine_df["rms_velocity"].values

    model = LinearRegression()
    model.fit(X, y)

    slope = model.coef_[0]
    intercept = model.intercept_

    current_rms = y[-1]

    # health calculation
    health = (current_rms / threshold) * 100
    if current_rms < 2.8:
        condition = "Good"
    elif current_rms < 4.5:
        condition = "Acceptable"
    else:
        condition = "Restricted"

    # ---------- TREND + RUL ----------
    status = "Stable"
    RUL = None

    if slope > 0.01:
        status = "Increasing"

        failure_month = (threshold - intercept) / slope
        current_month = len(machine_df) - 1

        RUL = failure_month - current_month

    # Record summary
    summary_rows.append({
        "Machine": machine,
        "Current RMS (mm/s)": round(current_rms, 3),
        "Health (%)": round(health, 2),
        "Trend slope": round(slope, 4),
        "Condition": condition,
        "RUL (months)": None if RUL is None else round(RUL, 2),
        "Status": status
    })

    # Plot
    future_x = np.arange(0, len(X)+6).reshape(-1, 1)
    future_pred = model.predict(future_x)

    plt.figure(figsize=(7, 4))
    plt.grid(True)

    plt.plot(future_x, future_pred, label=f"{machine} prediction")
    plt.plot(X, y, marker="o", label="Actual RMS")

    plt.axhline(4.5, linestyle="--", label="ISO Restricted limit")

    plt.title(f"Remaining Useful Life Prediction - {machine}")
    plt.xlabel("Month index")
    plt.ylabel("Velocity RMS (mm/s)")

    plt.legend()
    plt.show()

# Summary file
df_summary = pd.DataFrame(summary_rows)

print("\nMachine Health Summary\n")
# print(df_summary)
df_summary.to_csv("machine_health_summary.csv", index=False)
