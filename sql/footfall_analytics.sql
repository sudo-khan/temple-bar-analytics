-- ============================================================================
-- MODEL 1: Night-Time Economy (20:00-02:00) vs. Daytime Retail (12:00-16:00)
-- ============================================================================
WITH time_windows AS (
    SELECT
        location,
        is_weekend,
        CASE
            WHEN EXTRACT(HOUR FROM recorded_at) BETWEEN 12 AND 16 THEN 'Daytime Retail (12:00-16:00)'
            WHEN EXTRACT(HOUR FROM recorded_at) >= 20 OR EXTRACT(HOUR FROM recorded_at) <= 2 THEN 'Night Economy (20:00-02:00)'
            ELSE 'Off-Peak'
        END AS economy_window,
        hourly_footfall,
        hospitality_spend_index
    FROM fact_temple_bar_footfall
)
SELECT
    economy_window,
    is_weekend,
    ROUND(AVG(hourly_footfall), 1) AS avg_hourly_footfall,
    ROUND(AVG(hospitality_spend_index), 2) AS avg_spend_index
FROM time_windows
WHERE economy_window <> 'Off-Peak'
GROUP BY economy_window, is_weekend
ORDER BY economy_window, is_weekend DESC;

-- ============================================================================
-- MODEL 2: Corridor Ranking & Share of Total Annual Footfall
-- ============================================================================
SELECT
    location,
    SUM(hourly_footfall) AS total_annual_footfall,
    ROUND(AVG(hospitality_spend_index), 2) AS avg_spend_index,
    ROUND((SUM(hourly_footfall)::NUMERIC / SUM(SUM(hourly_footfall)) OVER ()) * 100, 2) AS footfall_share_pct,
    DENSE_RANK() OVER (ORDER BY SUM(hourly_footfall) DESC) AS corridor_rank
FROM fact_temple_bar_footfall
GROUP BY location
ORDER BY corridor_rank;
