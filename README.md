# Predictive Maintenance using Vibration Analysis (ISO 10816-3)

This project demonstrates a simple **Predictive Maintenance workflow** using vibration data from rotating machinery.
The objective is to analyze vibration signals, evaluate machine condition according to **ISO 10816-3**, visualize vibration trends, and estimate potential future failures using a simple machine learning model.

The workflow consists of three main parts:

1. **Data Preparation**
2. **Visualization of vibration trends**
3. **Prediction model for machine condition**

---

# Run script

1. Install environment for semi-system
   pip install -r requirement.txt
2. Run python script

## Data Preparation

python main.py

## Visualization of vibration trends

python visualization.py

## Prediction model for machine condition

## python prediction.py

# Project Structure

```
project/
│
├── raw_data/
│   ├── A_CH-06 A_NAA_1490__Jun24.txt
│   ├── A_Cooling Pump OAH 02_M1H_1480_Jun24.txt
│   └── A_Jockey pump_M1A_2925__Jun24.txt
│
├── main.py
├── services.py
├── visualization.py
├── prediction.py
│
├── master_df.csv
├── machine_health_summary.csv
└── README.md
```

---

# 1. Preparation

The preparation stage processes the raw vibration files and converts them into a structured dataset for analysis.

## main.py

This script performs the following tasks:

- Load vibration `.txt` files from the `raw_data` directory
- Convert **acceleration → velocity**
- Calculate **RMS velocity**
- Classify vibration condition based on **ISO 10816-3**
- Export the processed dataset into `master_df.csv`

Main processing steps:

1. Read vibration text files
2. Extract metadata from filename (machine name, code, RPM, month, year)
3. Convert acceleration to velocity using numerical integration
4. Compute RMS velocity for each machine
5. Save results into a master dataset

The output file:

```
master_df.csv
```

This file contains processed vibration data for all machines.

---

## services.py

This file contains the core utility functions used for vibration processing.

### Key Functions

#### parse_filename()

Extracts machine information from file names such as:

```
A_CH-06 A_NAA_1490__Jun24.txt
```

Extracted metadata includes:

- machine_name
- machine_code
- rpm
- month
- year

---

#### load_vibration_txt()

Reads vibration `.txt` files and removes header text.
The output contains:

- time (ms)
- acceleration

Machine metadata is also added to the dataframe.

---

#### acc_to_velocity()

Converts **acceleration to velocity** using numerical integration:

```
velocity = ∫ acceleration dt
```

The implementation uses:

```
scipy.integrate.cumulative_trapezoid
```

---

#### calculate_rms_velocity()

Calculates the **RMS velocity** of vibration signals:

```
RMS = sqrt(mean(v²))
```

This metric is commonly used for machine vibration monitoring.

---

#### iso10816_zone()

Classifies machine condition based on **ISO 10816-3 vibration severity levels**

| RMS Velocity   | Condition  |
| -------------- | ---------- |
| < 0.7 mm/s     | Excellent  |
| 0.7 – 2.8 mm/s | Good       |
| 2.8 – 4.5 mm/s | Acceptable |
| 4.5 – 7.1 mm/s | Restricted |
| > 7.1 mm/s     | Damage     |

---

# 2. Visualization Trend

## visualization.py

This script visualizes vibration trends across different months for each machine.

Steps performed:

1. Load processed data (`master_df.csv`)
2. Aggregate RMS velocity per machine per month
3. Convert month numbers to readable labels (Jun, Sep, Oct)
4. Plot vibration trend lines for each machine
5. Display ISO threshold reference lines

The visualization helps identify:

- vibration trends
- abnormal increases
- machine condition relative to ISO limits

Example output:

```
Vibration Trend Comparison
```

Machines are compared against ISO vibration thresholds.

---

# 3. Model (Prediction)

## prediction.py

This module performs a **basic predictive maintenance analysis** using linear regression.

### Model Used

```
LinearRegression (scikit-learn)
```

The model is used to estimate the **future vibration trend**.

---

### Steps

1. Load vibration dataset
2. Compute average RMS vibration per machine per month
3. Train a linear regression model
4. Estimate vibration trend slope
5. Predict future vibration levels
6. Estimate **Remaining Useful Life (RUL)**

---

### Health Calculation

Machine health is estimated as:

```
Health (%) = Current RMS / ISO Threshold
```

Threshold used:

```
4.5 mm/s
```

---

### Remaining Useful Life (RUL)

If vibration trend is increasing:

```
Failure Month = (Threshold − Intercept) / Slope
```

Then:

```
RUL = Failure Month − Current Month
```

If vibration is stable (slope ≤ 0.01), failure cannot be estimated.

---

### Output

The script generates:

```
machine_health_summary.csv
```

Example summary:

| Machine      | Current RMS | Health | Condition | RUL | Status |
| ------------ | ----------- | ------ | --------- | --- | ------ |
| A_CH-06      | 0.44        | 9.8%   | Good      | N/A | Stable |
| Cooling Pump | 0.60        | 13.3%  | Good      | N/A | Stable |
| Jockey Pump  | 1.10        | 24.4%  | Good      | N/A | Stable |

---

# Conclusion

This project demonstrates a simplified **Predictive Maintenance workflow**:

1. Signal processing of vibration data
2. Condition monitoring using ISO standards
3. Trend analysis and visualization
4. Failure prediction using machine learning

The analysis shows that all monitored machines currently operate within **good vibration conditions** and no immediate failure trend is detected.

---

# Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- SciPy

---

# Future Improvements

Possible improvements for this system include:

- Using more historical vibration data
- Applying advanced ML models (ARIMA, LSTM)
- Adding frequency-domain analysis (FFT)
- Building a real-time monitoring dashboard
- Implementing automated fault detection
