variable "project_id" {
  type        = string
  description = "GCP project ID for the RouteSense dev environment"
}

variable "region" {
  type        = string
  description = "Default GCP region"
  default     = "us-central1"
}

variable "dataset_location" {
  type        = string
  description = "BigQuery dataset location"
  default     = "US"
}
