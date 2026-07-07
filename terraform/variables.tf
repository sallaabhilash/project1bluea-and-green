variable "project_name" {
  description = "Project name"
  type        = string
  default     = "my-project"
}

variable "region" {
  description = "Cloud region"
  type        = string
  default     = "us-east-1"
}

variable "subscription_id" {
  description = "Azure subscription ID to use for deployments"
  type        = string
  default     = "98534b96-6d22-49ee-8b3b-eb0dc6c57893"
}
