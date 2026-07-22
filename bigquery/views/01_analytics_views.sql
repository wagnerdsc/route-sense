-- Convenience views over analytics / trusted dims.

CREATE OR REPLACE VIEW `routesense_analytics.v_sales_with_region` AS
SELECT
  s.sale_id,
  s.sale_ts,
  s.vehicle_id,
  s.customer_id,
  s.location_id,
  s.region_id,
  r.name AS region_name,
  s.net_amount_brl,
  s.payment_method,
  s.status
FROM `routesense_trusted.sales` AS s
LEFT JOIN `routesense_trusted.regions` AS r
  ON s.region_id = r.region_id;

CREATE OR REPLACE VIEW `routesense_analytics.v_vehicle_latest_event` AS
SELECT
  event_id,
  vehicle_id,
  region_id,
  location_id,
  event_ts,
  event_type,
  lat,
  lon,
  status
FROM `routesense_trusted.vehicle_events`
QUALIFY ROW_NUMBER() OVER (PARTITION BY vehicle_id ORDER BY event_ts DESC) = 1;

CREATE OR REPLACE VIEW `routesense_analytics.v_region_daily_kpis` AS
SELECT
  f.sale_date,
  f.region_id,
  r.name AS region_name,
  f.sale_count,
  f.active_vehicle_count,
  f.customer_count,
  f.net_amount_brl,
  w.avg_temp_c,
  w.total_precip_mm,
  w.dominant_condition
FROM `routesense_analytics.fct_daily_sales_by_region` AS f
LEFT JOIN `routesense_trusted.regions` AS r
  ON f.region_id = r.region_id
LEFT JOIN `routesense_analytics.fct_daily_weather_by_region` AS w
  ON f.sale_date = w.weather_date
 AND f.region_id = w.region_id;
