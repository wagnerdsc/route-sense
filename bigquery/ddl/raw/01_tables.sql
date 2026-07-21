-- Raw dimensions and facts (generator landing shape + ingestion metadata).

CREATE TABLE IF NOT EXISTS `routesense_raw.regions` (
  region_id STRING NOT NULL,
  name STRING NOT NULL,
  code STRING NOT NULL,
  centroid_lat FLOAT64,
  centroid_lon FLOAT64,
  is_active BOOL NOT NULL,
  notes STRING,
  ingested_at TIMESTAMP NOT NULL,
  source_system STRING NOT NULL,
  source_file STRING
);

CREATE TABLE IF NOT EXISTS `routesense_raw.locations` (
  location_id STRING NOT NULL,
  region_id STRING NOT NULL,
  name STRING NOT NULL,
  location_type STRING NOT NULL,
  lat FLOAT64 NOT NULL,
  lon FLOAT64 NOT NULL,
  address_synthetic STRING,
  is_active BOOL NOT NULL,
  ingested_at TIMESTAMP NOT NULL,
  source_system STRING NOT NULL,
  source_file STRING
);

CREATE TABLE IF NOT EXISTS `routesense_raw.vehicles` (
  vehicle_id STRING NOT NULL,
  region_id STRING NOT NULL,
  plate_synthetic STRING NOT NULL,
  display_name STRING NOT NULL,
  status STRING NOT NULL,
  capacity_cups INT64 NOT NULL,
  commissioned_at TIMESTAMP,
  ingested_at TIMESTAMP NOT NULL,
  source_system STRING NOT NULL,
  source_file STRING
);

CREATE TABLE IF NOT EXISTS `routesense_raw.products` (
  product_id STRING NOT NULL,
  sku STRING NOT NULL,
  name STRING NOT NULL,
  category STRING NOT NULL,
  unit_price_brl NUMERIC NOT NULL,
  cost_brl NUMERIC,
  is_active BOOL NOT NULL,
  tags STRING,
  ingested_at TIMESTAMP NOT NULL,
  source_system STRING NOT NULL,
  source_file STRING
);

CREATE TABLE IF NOT EXISTS `routesense_raw.customers` (
  customer_id STRING NOT NULL,
  synthetic_name STRING NOT NULL,
  synthetic_email STRING NOT NULL,
  loyalty_tier STRING NOT NULL,
  preferred_region_id STRING,
  created_at TIMESTAMP NOT NULL,
  ingested_at TIMESTAMP NOT NULL,
  source_system STRING NOT NULL,
  source_file STRING
);

CREATE TABLE IF NOT EXISTS `routesense_raw.sales` (
  sale_id STRING NOT NULL,
  vehicle_id STRING NOT NULL,
  customer_id STRING NOT NULL,
  location_id STRING NOT NULL,
  region_id STRING NOT NULL,
  sale_ts TIMESTAMP NOT NULL,
  payment_method STRING NOT NULL,
  status STRING NOT NULL,
  gross_amount_brl NUMERIC NOT NULL,
  discount_brl NUMERIC,
  net_amount_brl NUMERIC,
  channel STRING,
  ingested_at TIMESTAMP NOT NULL,
  source_system STRING NOT NULL,
  source_file STRING
)
PARTITION BY DATE(sale_ts)
CLUSTER BY region_id, vehicle_id;

CREATE TABLE IF NOT EXISTS `routesense_raw.sale_items` (
  sale_item_id STRING NOT NULL,
  sale_id STRING NOT NULL,
  product_id STRING NOT NULL,
  quantity INT64 NOT NULL,
  unit_price_brl NUMERIC NOT NULL,
  line_amount_brl NUMERIC NOT NULL,
  promo_code STRING,
  ingested_at TIMESTAMP NOT NULL,
  source_system STRING NOT NULL,
  source_file STRING
);

CREATE TABLE IF NOT EXISTS `routesense_raw.vehicle_events` (
  event_id STRING NOT NULL,
  vehicle_id STRING NOT NULL,
  region_id STRING NOT NULL,
  location_id STRING,
  event_ts TIMESTAMP NOT NULL,
  event_type STRING NOT NULL,
  lat FLOAT64 NOT NULL,
  lon FLOAT64 NOT NULL,
  speed_kmh FLOAT64,
  heading_deg FLOAT64,
  status STRING,
  ingested_at TIMESTAMP NOT NULL,
  source_system STRING NOT NULL,
  source_file STRING
)
PARTITION BY DATE(event_ts)
CLUSTER BY vehicle_id, event_type;

CREATE TABLE IF NOT EXISTS `routesense_raw.reviews` (
  review_id STRING NOT NULL,
  customer_id STRING NOT NULL,
  sale_id STRING,
  vehicle_id STRING,
  product_id STRING,
  rating INT64 NOT NULL,
  review_ts TIMESTAMP NOT NULL,
  comment_synthetic STRING NOT NULL,
  ingested_at TIMESTAMP NOT NULL,
  source_system STRING NOT NULL,
  source_file STRING
)
PARTITION BY DATE(review_ts)
CLUSTER BY rating;

CREATE TABLE IF NOT EXISTS `routesense_raw.weather` (
  weather_id STRING NOT NULL,
  region_id STRING NOT NULL,
  observed_at TIMESTAMP NOT NULL,
  temp_c FLOAT64 NOT NULL,
  precip_mm FLOAT64 NOT NULL,
  condition_code STRING NOT NULL,
  humidity_pct FLOAT64,
  wind_kmh FLOAT64,
  ingested_at TIMESTAMP NOT NULL,
  source_system STRING NOT NULL,
  source_file STRING
)
PARTITION BY DATE(observed_at)
CLUSTER BY region_id;
