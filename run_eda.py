import os
from glob import glob
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style='whitegrid')
plt.rcParams['figure.figsize'] = (12, 5)

# Locate csv files
data_dir = os.path.abspath('.')
csv_files = sorted(glob(os.path.join(data_dir, 'sensor_data_2025-03-*.csv')))
print('Found CSV files:', csv_files)

# Read and concatenate
dfs = []
for f in csv_files:
    print('Reading', f)
    df = pd.read_csv(f, parse_dates=['timestamp'])
    dfs.append(df)

if not dfs:
    raise SystemExit('No CSV files found to process.')

df_all = pd.concat(dfs, ignore_index=True)
# Ensure timestamp is datetime and set index
df_all['timestamp'] = pd.to_datetime(df_all['timestamp'])
df_all = df_all.set_index('timestamp').sort_index()

# Create folders
os.makedirs('plots', exist_ok=True)
os.makedirs('outputs', exist_ok=True)

# Sensors
sensors = ['temperature', 'humidity', 'light', 'pH', 'electrical_conductivity']
for s in sensors:
    if s not in df_all.columns:
        raise SystemExit(f'Missing expected column: {s}')

# Basic stats
stats = df_all[sensors].agg(['mean', 'min', 'max', 'var']).transpose()
stats = stats.rename(columns={'var':'variance'})
stats.to_csv('outputs/summary_stats.csv')
print('Wrote outputs/summary_stats.csv')

# Save combined
df_all.to_csv('outputs/combined_sensor_data.csv')
print('Wrote outputs/combined_sensor_data.csv')

# Time-series plots
fig, axes = plt.subplots(3, 1, sharex=True, figsize=(14, 10))
df_all['temperature'].plot(ax=axes[0], color='tab:red')
axes[0].set_ylabel('Temperature (°C)')
axes[0].set_title('Temperature (5s samples)')

df_all['humidity'].plot(ax=axes[1], color='tab:blue')
axes[1].set_ylabel('Humidity (%)')
axes[1].set_title('Humidity')

df_all['light'].plot(ax=axes[2], color='tab:orange')
axes[2].set_ylabel('Light (units)')
axes[2].set_title('Light')
plt.tight_layout()
fig.savefig('plots/timeseries_temp_hum_light.png', dpi=150)
plt.close(fig)
print('Wrote plots/timeseries_temp_hum_light.png')

# Correlation heatmap
corr = df_all[['temperature', 'humidity', 'light']].corr()
plt.figure(figsize=(6,5))
sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm')
plt.title('Correlation (temp, humidity, light)')
plt.tight_layout()
plt.savefig('plots/corr_temp_hum_light.png', dpi=150)
plt.close()
print('Wrote plots/corr_temp_hum_light.png')

# Hourly mean light
hourly = df_all[['light']].copy()
hourly['hour'] = hourly.index.hour
hour_mean = hourly.groupby('hour').mean()
plt.figure(figsize=(8,4))
sns.lineplot(x=hour_mean.index, y='light', data=hour_mean, marker='o')
plt.xlabel('Hour of day')
plt.ylabel('Mean light')
plt.title('Average light by hour of day (week)')
plt.xticks(range(0,24))
plt.grid(True)
plt.tight_layout()
plt.savefig('plots/hourly_mean_light.png', dpi=150)
plt.close()
print('Wrote plots/hourly_mean_light.png')

print('EDA run completed.')
