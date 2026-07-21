# ---------------------------------------------------------------------------
# Artifact Registry module — variable contract (no resources in Phase 0)
# ---------------------------------------------------------------------------

variable "project_id" {
  type        = string
  description = "GCP project ID"
}

variable "location" {
  type        = string
  description = "Repository location"
  default     = "us-central1"
}

variable "repository_id" {
  type        = string
  description = "Artifact Registry repository ID"
  default     = "routesense"
}
