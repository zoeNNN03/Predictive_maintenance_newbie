import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import cumulative_trapezoid as cumtrapz
from sklearn.linear_model import LinearRegression

dict_date = {
    "Jan": "01",
    "Feb": "02",
    "Mar": "03",
    "Apr": "04",
    "May": "05",
    "Jun": "06",
    "Jul": "07",
    "Aug": "08",
    "Sep": "09",
    "Oct": "10",
    "Nov": "11",
    "Dec": "12"
}


def parse_filename(filename):
    """
    Parse the filename to extract date and time information.
    The expected filename format is:    'A_CH-06 A_NAA_1490__Jun24.txt'
                                        'A_Cooling Pump OAH 02_M1H_1480_Jun24.txt'
                                        'A_Jockey pump_M1A_2925__Jun24.txt'
    """
    basefilename = os.path.basename(filename)
    name = os.path.splitext(basefilename)[0]
    name = name.replace("__", "_")
    name = name.replace(" ", "_")
    parts = name.rsplit("_", 3)

    machine_name = parts[0]
    machine_code = parts[1]
    rpm = parts[2]

    date = parts[3]
    data = {
        "machine_name": machine_name,
        "machine_code": machine_code,
        "rpm": rpm,
        "month": dict_date.get(date[:-2], date[:-2]),
        "year": "20" + date[-2:] if len(date) == 4 else date[-2:]
    }
    return data

# รวมข้อมูลจากไฟล์ .txt และตัด Header ออก


def load_vibration_txt(file):
    data = []
    start = False
    with open(file, "r") as f:
        metaData = parse_filename(file)
        for line in f:

            if "Time" in line and "Amplitude" in line:
                start = True
                continue

            if start:

                parts = line.split()

                for i in range(0, len(parts), 2):
                    try:
                        t = float(parts[i])
                        a = float(parts[i+1])
                        data.append([t, a])
                    except:
                        pass
    df = pd.DataFrame(data, columns=["time_ms", "acceleration"])
    df["machine_name"] = metaData["machine_name"]
    df["machine_code"] = metaData["machine_code"]
    df["rpm"] = metaData["rpm"]
    df["month"] = metaData["month"]
    df["year"] = metaData["year"]
    return df


def acc_to_velocity(df):

    time = df["time_ms"] / 1000   # ms → second
    acc = df["acceleration"]

    velocity = cumtrapz(acc, time, initial=0)

    df["velocity"] = velocity
    return df


def iso10816_zone(v):
    if v < 0.7:
        return "Excellent"
    elif v < 2.8:
        return "Good"
    elif v < 4.5:
        return "Acceptable"
    elif v < 7.1:
        return "Restricted"
    else:
        return "Damage"


def calculate_rms_velocity(group):

    v = group["velocity"]

    rms = np.sqrt(np.mean(v**2))
    iso10816_result = iso10816_zone(rms)

    return pd.Series({
        "rms_velocity": rms,
        "iso10816_result": iso10816_result
    })
