# Development environment
#
# Purpose: Compose RouteSense modules for a personal / sandbox GCP project.
# No remote state or provider credentials are committed.
#

terraform {
  required_version = ">= 1.5.0"

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 6.0"
    }
  }

  # backend "gcs" { ... }  # enable when state bucket exists
}

provider "google" {
  project = var.project_id
  region  = var.region
}

# module "bigquery" {
#   source           = "../../modules/bigquery"
#   project_id       = var.project_id
#   dataset_location = var.dataset_location
# }
#
# module "artifact_registry" { ... }
# module "cloud_storage" { ... }
# module "iam" { ... }
# module "cloud_run" { ... }
