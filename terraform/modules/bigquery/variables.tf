# ---------------------------------------------------------------------------
# BigQuery module — variable contract (no resources in Phase 0)
# ---------------------------------------------------------------------------

variable "project_id" {
  type        = string
  description = "GCP project ID"
}

variable "dataset_location" {
  type        = string
  description = "BigQuery dataset location"
  default     = "US"
}

variable "labels" {
  type        = map(string)
  description = "Resource labels"
  default     = {}
}

# resource "google_bigquery_dataset" "raw" { ... }
# resource "google_bigquery_dataset" "trusted" { ... }
# resource "google_bigquery_dataset" "analytics" { ... }
