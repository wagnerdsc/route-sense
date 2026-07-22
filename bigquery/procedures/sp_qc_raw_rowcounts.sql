-- Lightweight row-count QC procedure (run after loads).

CREATE OR REPLACE PROCEDURE `routesense_trusted.sp_qc_raw_rowcounts`()
BEGIN
  CREATE OR REPLACE TABLE `routesense_trusted.qc_raw_rowcounts` AS
  SELECT 'regions' AS table_name, COUNT(*) AS row_count FROM `routesense_raw.regions`
  UNION ALL SELECT 'locations', COUNT(*) FROM `routesense_raw.locations`
  UNION ALL SELECT 'vehicles', COUNT(*) FROM `routesense_raw.vehicles`
  UNION ALL SELECT 'products', COUNT(*) FROM `routesense_raw.products`
  UNION ALL SELECT 'customers', COUNT(*) FROM `routesense_raw.customers`
  UNION ALL SELECT 'sales', COUNT(*) FROM `routesense_raw.sales`
  UNION ALL SELECT 'sale_items', COUNT(*) FROM `routesense_raw.sale_items`
  UNION ALL SELECT 'vehicle_events', COUNT(*) FROM `routesense_raw.vehicle_events`
  UNION ALL SELECT 'reviews', COUNT(*) FROM `routesense_raw.reviews`
  UNION ALL SELECT 'weather', COUNT(*) FROM `routesense_raw.weather`;
END;
