import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Set seed for reproducibility
np.random.seed(42)

# Generate 1 year of hourly timestamps (~8,760 hours * 4 locations = ~35,040 records)
start_date = datetime(2025, 1, 1, 0, 0)
hours = 365 * 24
timestamps = [start_date + timedelta(hours=i) for i in range(hours)]

locations = ["Temple Bar Square", "Crown Alley", "Fleet Street", "Merchants Arch"]

data = []

for ts in timestamps:
    day_of_week = ts.weekday()  # 0=Mon, 6=Sun
    hour = ts.hour
    is_weekend = 1 if day_of_week in [4, 5, 6] else 0
    
    # Base footfall modeling: Higher during afternoon (12-16) and night peak (20-02)
    for loc in locations:
        base = np.random.randint(50, 150)
        
        # Daytime retail peak (12:00 - 16:00)
        if 12 <= hour <= 16:
            base += np.random.randint(200, 400)
        # Night-time economy peak (20:00 - 02:00)
        elif hour >= 20 or hour <= 2:
            multiplier = 2.5 if is_weekend else 1.5
            base += int(np.random.randint(350, 700) * multiplier)
        
        # Location specific multipliers
        if loc == "Temple Bar Square":
            base = int(base * 1.3)
        elif loc == "Merchants Arch":
            base = int(base * 0.85)

        # Hospitality spend index correlates with night hours & weekend
        spend_index = round((base * np.random.uniform(0.12, 0.25)) + (50 if is_weekend else 10), 2)
        
        data.append({
            "timestamp": ts.strftime("%Y-%m-%d %H:%M:%S"),
            "location": loc,
            "hourly_footfall": base,
            "hospitality_spend_index": spend_index,
            "is_weekend": is_weekend
        })

df = pd.DataFrame(data)
df.to_csv("temple_bar_footfall.csv", index=False)
print(f"Dataset generated successfully with {len(df):,} records: temple_bar_footfall.csv")
