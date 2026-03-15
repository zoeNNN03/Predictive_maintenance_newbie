import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("master_df.csv")

trend_df = (
    df.groupby(["machine_name", "month"])
    .agg({
        "rms_velocity": "mean"
    })
    .reset_index()
)

convert_month = {
    6: "Jun",
    9: "Sep",
    10: "Oct"
}
trend_df["month"] = trend_df["month"].astype(int).map(convert_month)
month_order = ["Jun", "Sep", "Oct"]

trend_df["month"] = pd.Categorical(
    trend_df["month"],
    categories=month_order,
    ordered=True
)

trend_df = trend_df.sort_values("month")
# print(trend_df)

plt.figure(figsize=(8, 5))
plt.grid(True)
plt.ylim(0, 3)

for machine in trend_df["machine_name"].unique():

    machine_df = trend_df[trend_df["machine_name"] == machine]

    plt.plot(
        machine_df["month"],
        machine_df["rms_velocity"],
        marker="o",
        label=machine
    )

# ISO thresholds
plt.axhline(0.7, linestyle="--", label="ISO Excellent")
plt.axhline(2.8, linestyle="--", label="ISO Good limit")
# plt.axhline(4.5, linestyle="--", label="ISO Acceptable limit")
# plt.axhline(7.1, linestyle="--", label="ISO Restricted limit")

plt.title("Vibration Trend Comparison")
plt.ylabel("Velocity RMS (mm/s)")
plt.xlabel("Month")

plt.legend()
plt.show()
