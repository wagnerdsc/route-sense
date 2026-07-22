-- Trusted layer: typed, deduplicated entity tables built from raw.
-- Prefer CREATE OR REPLACE TABLE ... AS SELECT for batch rebuilds.

CREATE OR REPLACE TABLE `routesense_trusted.regions` AS
SELECT
  region_id,
  name,
  code,
  centroid_lat,
  centroid_lon,
  is_active,
  notes,
  ingested_at
FROM `routesense_raw.regions`
QUALIFY ROW_NUMBER() OVER (PARTITION BY region_id ORDER BY ingested_at DESC) = 1;

CREATE OR REPLACE TABLE `routesense_trusted.locations` AS
SELECT
  location_id,
  region_id,
  name,
  location_type,
  lat,
  lon,
  address_synthetic,
  is_active,
  ingested_at
FROM `routesense_raw.locations`
QUALIFY ROW_NUMBER() OVER (PARTITION BY location_id ORDER BY ingested_at DESC) = 1;

CREATE OR REPLACE TABLE `routesense_trusted.vehicles` AS
SELECT
  vehicle_id,
  region_id,
  plate_synthetic,
  display_name,
  status,
  capacity_cups,
  commissioned_at,
  ingested_at
FROM `routesense_raw.vehicles`
QUALIFY ROW_NUMBER() OVER (PARTITION BY vehicle_id ORDER BY ingested_at DESC) = 1;

CREATE OR REPLACE TABLE `routesense_trusted.products` AS
SELECT
  product_id,
  sku,
  name,
  category,
  unit_price_brl,
  cost_brl,
  is_active,
  tags,
  ingested_at
FROM `routesense_raw.products`
QUALIFY ROW_NUMBER() OVER (PARTITION BY product_id ORDER BY ingested_at DESC) = 1;

CREATE OR REPLACE TABLE `routesense_trusted.customers` AS
SELECT
  customer_id,
  synthetic_name,
  synthetic_email,
  loyalty_tier,
  NULLIF(preferred_region_id, '') AS preferred_region_id,
  created_at,
  ingested_at
FROM `routesense_raw.customers`
QUALIFY ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY ingested_at DESC) = 1;

CREATE OR REPLACE TABLE `routesense_trusted.sales`
PARTITION BY DATE(sale_ts)
CLUSTER BY region_id, vehicle_id
AS
SELECT
  sale_id,
  vehicle_id,
  customer_id,
  location_id,
  region_id,
  sale_ts,
  payment_method,
  status,
  gross_amount_brl,
  IFNULL(discount_brl, 0) AS discount_brl,
  IFNULL(net_amount_brl, gross_amount_brl - IFNULL(discount_brl, 0)) AS net_amount_brl,
  channel,
  ingested_at
FROM `routesense_raw.sales`
WHERE status IN ('completed', 'refunded', 'cancelled')
QUALIFY ROW_NUMBER() OVER (PARTITION BY sale_id ORDER BY ingested_at DESC) = 1;

CREATE OR REPLACE TABLE `routesense_trusted.sale_items`
CLUSTER BY sale_id, product_id
AS
SELECT
  i.sale_item_id,
  i.sale_id,
  i.product_id,
  i.quantity,
  i.unit_price_brl,
  i.line_amount_brl,
  NULLIF(i.promo_code, '') AS promo_code,
  s.sale_ts,
  s.region_id,
  i.ingested_at
FROM `routesense_raw.sale_items` AS i
INNER JOIN `routesense_trusted.sales` AS s
  ON i.sale_id = s.sale_id
QUALIFY ROW_NUMBER() OVER (PARTITION BY i.sale_item_id ORDER BY i.ingested_at DESC) = 1;

CREATE OR REPLACE TABLE `routesense_trusted.vehicle_events`
PARTITION BY DATE(event_ts)
CLUSTER BY vehicle_id, event_type
AS
SELECT
  event_id,
  vehicle_id,
  region_id,
  NULLIF(location_id, '') AS location_id,
  event_ts,
  event_type,
  lat,
  lon,
  speed_kmh,
  heading_deg,
  status,
  ingested_at
FROM `routesense_raw.vehicle_events`
QUALIFY ROW_NUMBER() OVER (PARTITION BY event_id ORDER BY ingested_at DESC) = 1;

CREATE OR REPLACE TABLE `routesense_trusted.reviews`
PARTITION BY DATE(review_ts)
CLUSTER BY rating
AS
SELECT
  review_id,
  customer_id,
  NULLIF(sale_id, '') AS sale_id,
  NULLIF(vehicle_id, '') AS vehicle_id,
  NULLIF(product_id, '') AS product_id,
  rating,
  review_ts,
  comment_synthetic,
  ingested_at
FROM `routesense_raw.reviews`
WHERE rating BETWEEN 1 AND 5
QUALIFY ROW_NUMBER() OVER (PARTITION BY review_id ORDER BY ingested_at DESC) = 1;

CREATE OR REPLACE TABLE `routesense_trusted.weather`
PARTITION BY DATE(observed_at)
CLUSTER BY region_id
AS
SELECT
  weather_id,
  region_id,
  observed_at,
  temp_c,
  precip_mm,
  condition_code,
  humidity_pct,
  wind_kmh,
  ingested_at
FROM `routesense_raw.weather`
QUALIFY ROW_NUMBER() OVER (PARTITION BY weather_id ORDER BY ingested_at DESC) = 1;
