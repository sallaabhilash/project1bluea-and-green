# Deliverables

This repo includes the required project deliverables for the Azure deployment and monitoring assignment.

## Files submitted

- `app.py` - Flask payment service implementation
- `Dockerfile` - container build definition
- `requirements.txt` - Python dependencies
- `terraform/provider.tf` - AzureRM provider configuration
- `terraform/variables.tf` - Terraform variables
- `terraform/main.tf` - Azure resource group configuration
- `k8s/blue-deployment.yaml` - blue deployment manifest with probes
- `k8s/green-deployment.yaml` - green deployment manifest with probes
- `k8s/service.yaml` - Kubernetes service manifest
- `azure-pipelines.yml` - Azure DevOps CI/CD pipeline definition
- `monitoring.md` - monitoring and alerting guidance
- `README.md` - project overview and usage
- `create_summary_pdf.py` - script to generate `deployment_summary.pdf`
- `deployment_summary.pdf` - deployment summary report

## Step 15: Alerting

The monitoring guidance includes alerting rules for:
- pod restart spikes
- container CPU and memory threshold breaches
- liveness/readiness probe failures
- AKS node health issues

A sample Log Analytics query and alert configuration workflow are documented in `monitoring.md`.
