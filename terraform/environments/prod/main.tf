# Production / portfolio demo environment
#
# Purpose: Stable RouteSense demo stack. Apply only with reviewed plans.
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
