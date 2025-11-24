# IoT Sensor Data EDA (March 1–7, 2025)

Dataset source: Grant No.BR24992852 “Intelligent models and methods of Smart City digital ecosystem for sustainable development and the citizens’ quality of life improvement”.

This project contains exploratory data analysis performed on daily CSV files collected by IoT sensors (one record every 5 seconds). The sensors recorded temperature, humidity, light, pH, and electrical conductivity.

Files created by this analysis (saved in the project root):

- `EDA_sensor_notebook.ipynb` — Jupyter notebook with code for loading, cleaning, plotting and summarizing the data.
- `outputs/summary_stats.csv` — Basic statistics (mean, min, max, variance) for each sensor.
- `outputs/combined_sensor_data.csv` — Concatenated dataset covering the whole week.
- `plots/timeseries_temp_hum_light.png` — Time-series plots for temperature, humidity, and light.
- `plots/corr_temp_hum_light.png` — Correlation heatmap for temperature, humidity and light.
- `plots/hourly_mean_light.png` — Average light by hour showing day/night cycles.

How to run (Windows PowerShell):

```powershell
# (optional) create and activate a virtual env
python -m venv .venv; .\.venv\Scripts\Activate.ps1
# install dependencies
pip install -r requirements.txt
# start JupyterLab/Notebook and open the notebook
jupyter notebook EDA_sensor_notebook.ipynb
```

Key findings (illustrative — run the notebook to reproduce exact numbers):

- The `light` sensor shows clear day/night cycles when aggregating by hour (see `plots/hourly_mean_light.png`).
- Temperature and humidity show the expected inverse-like relationship at many hours (correlation analysis saved in `plots/corr_temp_hum_light.png`).
- Basic per-sensor statistics are in `outputs/summary_stats.csv`.

Notes:
- The notebook saves plots and outputs so you can view them without re-running the whole notebook.
- For large-scale downstream analysis, consider resampling (e.g., 1-minute averages) to reduce data size.

Contact / Next steps:
- Add anomaly detection and sensor-failure checks.
- Build dashboards or interactive visualizations (Plotly/Dash) for real-time monitoring.
