# Temple Bar Commercial District & Tourism Analytics 🇮🇪

## Overview
An end-to-end data analytics pipeline modeling **35,040** hourly pedestrian footfall and hospitality spend records across four major corridors in Dublin's Temple Bar district (Temple Bar Square, Crown Alley, Fleet Street, and Merchants Arch). Evaluates night-time economy surges (20:00–02:00) against daytime retail baselines (12:00–16:00) to support location intelligence and staffing allocation.

## Visualizations
![Hourly Trends](temple_bar_hourly_trends.png)

## Key Insights
* **Night-Time Spikes:** Weekend night-time economy windows (20:00–02:00) exhibit a major surge in both pedestrian volume and hospitality spend compared to daytime retail baselines (12:00–16:00).
* **Corridor Density:** Temple Bar Square accounts for the highest annual footfall share across all four monitored corridors.

## Tech Stack
* **Language:** Python 3.10+ (Pandas, NumPy, Matplotlib, Seaborn)
* **Database:** PostgreSQL (`sql/schema.sql`, `sql/footfall_analytics.sql` with time-windowing & corridor ranking queries)

## Repository Structure
```text
.
├── sql/
│   ├── schema.sql                    # PostgreSQL table DDL & indexes
│   └── footfall_analytics.sql        # Night vs. day windowing & corridor share SQL
├── generate_data.py                  # Annual hourly footfall & spend simulator
├── analyze_and_plot.py               # Dual-axis footfall vs. spend chart generator
├── temple_bar_footfall.csv           # Generated hourly corridor dataset
├── temple_bar_hourly_trends.png      # Hourly footfall & spend visualization
├── requirements.txt
└── README.md
```

## How to Run Locally
```bash
git clone https://github.com/sudo-khan/temple-bar-analytics.git
cd temple-bar-analytics
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python generate_data.py
python analyze_and_plot.py
```
