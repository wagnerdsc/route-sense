-- Analytics consumption models (daily grains).

CREATE OR REPLACE TABLE `routesense_analytics.fct_daily_sales_by_vehicle`
PARTITION BY sale_date
CLUSTER BY region_id, vehicle_id
AS
SELECT
  DATE(sale_ts, 'America/Sao_Paulo') AS sale_date,
  region_id,
  vehicle_id,
  COUNT(*) AS sale_count,
  SUM(gross_amount_brl) AS gross_amount_brl,
  SUM(discount_brl) AS discount_brl,
  SUM(net_amount_brl) AS net_amount_brl,
  COUNTIF(status = 'completed') AS completed_sale_count
FROM `routesense_trusted.sales`
GROUP BY 1, 2, 3;

CREATE OR REPLACE TABLE `routesense_analytics.fct_daily_sales_by_region`
PARTITION BY sale_date
CLUSTER BY region_id
AS
SELECT
  DATE(sale_ts, 'America/Sao_Paulo') AS sale_date,
  region_id,
  COUNT(*) AS sale_count,
  COUNT(DISTINCT vehicle_id) AS active_vehicle_count,
  COUNT(DISTINCT customer_id) AS customer_count,
  SUM(net_amount_brl) AS net_amount_brl
FROM `routesense_trusted.sales`
WHERE status = 'completed'
GROUP BY 1, 2;

CREATE OR REPLACE TABLE `routesense_analytics.fct_product_daily`
PARTITION BY sale_date
CLUSTER BY product_id
AS
SELECT
  DATE(sale_ts, 'America/Sao_Paulo') AS sale_date,
  product_id,
  region_id,
  SUM(quantity) AS units_sold,
  SUM(line_amount_brl) AS line_amount_brl
FROM `routesense_trusted.sale_items`
GROUP BY 1, 2, 3;

CREATE OR REPLACE TABLE `routesense_analytics.fct_daily_weather_by_region`
PARTITION BY weather_date
CLUSTER BY region_id
AS
SELECT
  DATE(observed_at, 'America/Sao_Paulo') AS weather_date,
  region_id,
  AVG(temp_c) AS avg_temp_c,
  SUM(precip_mm) AS total_precip_mm,
  APPROX_TOP_COUNT(condition_code, 1)[OFFSET(0)].value AS dominant_condition
FROM `routesense_trusted.weather`
GROUP BY 1, 2;

CREATE OR REPLACE TABLE `routesense_analytics.fct_daily_reviews`
PARTITION BY review_date
AS
SELECT
  DATE(review_ts, 'America/Sao_Paulo') AS review_date,
  AVG(rating) AS avg_rating,
  COUNT(*) AS review_count,
  COUNTIF(rating <= 2) AS low_rating_count
FROM `routesense_trusted.reviews`
GROUP BY 1;
