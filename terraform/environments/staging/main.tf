# Staging environment
#
# Purpose: Pre-production RouteSense infrastructure. Same module composition
# as dev with stricter IAM and separate datasets.
#

terraform {
  required_version = ">= 1.5.0"

  required_providers {
    google = {
      source  = "hashicorp/google"
      version = "~> 6.0"
    }
  }
}

provider "google" {
  project = var.project_id
  region  = var.region
}

# Module wiring mirrors environments/dev once Phase 1+ infra lands.
