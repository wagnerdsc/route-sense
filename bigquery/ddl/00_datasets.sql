-- Create RouteSense datasets (no project id hard-coded).
-- Usage: bq query --project_id="$GCP_PROJECT_ID" --use_legacy_sql=false < this file

CREATE SCHEMA IF NOT EXISTS `routesense_raw`
OPTIONS (description = 'RouteSense raw landing layer', location = 'US');

CREATE SCHEMA IF NOT EXISTS `routesense_trusted`
OPTIONS (description = 'RouteSense trusted conformed layer', location = 'US');

CREATE SCHEMA IF NOT EXISTS `routesense_analytics`
OPTIONS (description = 'RouteSense analytics consumption layer', location = 'US');
