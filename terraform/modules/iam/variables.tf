# ---------------------------------------------------------------------------
# IAM module — variable contract (no resources in Phase 0)
# ---------------------------------------------------------------------------

variable "project_id" {
  type        = string
  description = "GCP project ID"
}

variable "api_sa_id" {
  type        = string
  description = "Service account ID for the FastAPI runtime"
  default     = "routesense-api"
}

variable "generator_sa_id" {
  type        = string
  description = "Service account ID for the data generator"
  default     = "routesense-generator"
}
