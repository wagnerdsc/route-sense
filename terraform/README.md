# Terraform

#
# Purpose: Infrastructure as Code for RouteSense on Google Cloud —
# BigQuery, Cloud Run, Artifact Registry, Cloud Storage, and IAM.
# Modules are stubs in Phase 0; wire them in environments when deploying.
#

## Layout

```
terraform/
├── modules/
│   ├── bigquery/            # Datasets & dataset IAM
│   ├── cloud_run/           # API (and later UI) services
│   ├── artifact_registry/   # Container images
│   ├── cloud_storage/       # Landing / staging buckets
│   └── iam/                 # Service accounts & bindings
├── environments/
│   ├── dev/
│   ├── staging/
│   └── prod/
└── README.md
```

## Usage (later)

```bash
cd terraform/environments/dev
cp terraform.tfvars.example terraform.tfvars
terraform init
terraform plan
```

Do not commit real `terraform.tfvars` or state files.
