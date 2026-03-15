import os
import pandas as pd
from services import load_vibration_txt, acc_to_velocity, calculate_rms_velocity, iso10816_zone
folder_input = "raw_data/"
master_df = pd.DataFrame()


for file in os.listdir(folder_input):
    if file.endswith(".txt"):
        df = load_vibration_txt(os.path.join(folder_input, file))
        df = acc_to_velocity(df)
        master_df = pd.concat([master_df, df], ignore_index=True)

# คำนวณค่า RMS Velocity สำหรับแต่ละแถวใน master_df โดยแบ่งตาม machine_name, machine_code, rpm
result = (
    master_df
    .groupby(["machine_name", "machine_code", "rpm"])
    .apply(calculate_rms_velocity)
    .reset_index()
)

master_df = master_df.merge(
    result,
    on=["machine_name", "machine_code", "rpm"],
    how="left"
)

master_df.to_csv("master_df.csv", index=False)
