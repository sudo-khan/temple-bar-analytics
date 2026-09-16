import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv("temple_bar_footfall.csv")
df['timestamp'] = pd.to_datetime(df['timestamp'])
df['hour'] = df['timestamp'].dt.hour

# Group by hour to see daily cycle
hourly_summary = df.groupby('hour').agg({
    'hourly_footfall': 'mean',
    'hospitality_spend_index': 'mean'
}).reset_index()

# Plot setting
plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
fig, ax1 = plt.subplots(figsize=(10, 5))

color = 'tab:blue'
ax1.set_xlabel('Hour of Day (00:00 - 23:00)', fontsize=11, fontweight='bold')
ax1.set_ylabel('Average Hourly Footfall', color=color, fontsize=11, fontweight='bold')
ax1.plot(hourly_summary['hour'], hourly_summary['hourly_footfall'], color=color, linewidth=2.5, marker='o', label='Footfall')
ax1.tick_params(axis='y', labelcolor=color)

# Highlight Night-Time Economy window
ax1.axvspan(20, 23.9, color='purple', alpha=0.15, label='Night Economy Peak (20:00-02:00)')
ax1.axvspan(0, 2, color='purple', alpha=0.15)

# Secondary axis for spend index
ax2 = ax1.twinx()  
color = 'tab:red'
ax2.set_ylabel('Hospitality Spend Index', color=color, fontsize=11, fontweight='bold')
ax2.plot(hourly_summary['hour'], hourly_summary['hospitality_spend_index'], color=color, linewidth=2, linestyle='--', label='Spend Index')
ax2.tick_params(axis='y', labelcolor=color)

plt.title('Temple Bar: Hourly Pedestrian Footfall vs. Hospitality Spend Index', fontsize=13, fontweight='bold', pad=15)
fig.tight_layout()
plt.savefig("temple_bar_hourly_trends.png", dpi=300)
print("Plot successfully saved as 'temple_bar_hourly_trends.png'")
