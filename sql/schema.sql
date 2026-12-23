DROP TABLE IF EXISTS fact_temple_bar_footfall;

CREATE TABLE fact_temple_bar_footfall (
    recorded_at TIMESTAMP NOT NULL,
    location VARCHAR(60) NOT NULL,
    hourly_footfall INT NOT NULL CHECK (hourly_footfall >= 0),
    hospitality_spend_index NUMERIC(10,2) NOT NULL CHECK (hospitality_spend_index >= 0),
    is_weekend SMALLINT NOT NULL CHECK (is_weekend IN (0, 1)),
    PRIMARY KEY (recorded_at, location)
);

CREATE INDEX idx_temple_bar_loc_time ON fact_temple_bar_footfall(location, recorded_at);
