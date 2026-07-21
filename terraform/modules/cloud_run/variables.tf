# ---------------------------------------------------------------------------
# Cloud Run module — variable contract (no resources in Phase 0)
# ---------------------------------------------------------------------------

variable "project_id" {
  type        = string
  description = "GCP project ID"
}

variable "region" {
  type        = string
  description = "Cloud Run region"
  default     = "us-central1"
}

variable "service_name" {
  type        = string
  description = "Cloud Run service name"
  default     = "routesense-api"
}

variable "image" {
  type        = string
  description = "Container image URI in Artifact Registry"
  default     = ""
}
