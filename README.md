# Payment Service Deployment

This repository contains a simple Flask-based payment service, containerized with Docker, and configured for Azure AKS deployment using Kubernetes manifests and a Terraform scaffold.

## Contents

- `app.py` - Flask service with `/`, `/health`, and `/payment` endpoints.
- `Dockerfile` - container image build instructions.
- `requirements.txt` - Flask dependency.
- `terraform/` - Azure resource group and provider configuration.
- `k8s/` - Kubernetes manifests for blue/green deployment and service.
- `azure-pipelines.yml` - Azure DevOps pipeline definition.
- `monitoring.md` - monitoring guidance for AKS and Azure Monitor.

## Azure DevOps Pipeline

The pipeline is defined in `azure-pipelines.yml` and includes two stages:

1. **Build**
   - Uses Python 3.11
   - Installs dependencies from `requirements.txt`
   - Validates Python source
   - Builds and pushes a Docker image to Azure Container Registry (ACR)

2. **Deploy**
   - Connects to AKS using Azure CLI
   - Applies Kubernetes manifests
   - Updates the image for both blue and green deployments
   - Waits for successful rollouts

### Required pipeline variables

Set these pipeline variables in Azure DevOps or your YAML pipeline environment:

- `ACR_NAME` - Azure Container Registry login server or name
- `AKS_CLUSTER_NAME` - AKS cluster name
- `AKS_RESOURCE_GROUP` - resource group containing the AKS cluster
- `AZURE_SERVICE_CONNECTION` - Azure DevOps service connection name for Azure

### Deploy behavior

The deployment step applies the current manifests and then updates:

- `payment-service-blue`
- `payment-service-green`

Both deployments use the newly built image tag from `$(Build.BuildId)`.

## Monitoring

The project includes Kubernetes liveness and readiness probes in the blue/green deployment manifests for `/health`.

See `monitoring.md` for Azure Monitor, AKS Container Insights, and alerting setup guidance.

## Deliverables

The submission package includes:
- `app.py`
- `Dockerfile`
- `requirements.txt`
- `terraform/` configuration files
- `k8s/` Kubernetes manifests
- `azure-pipelines.yml`
- `monitoring.md`
- `README.md`
- `create_summary_pdf.py` (generates `deployment_summary.pdf`)
- `deployment_summary.pdf` (summary report)

## Local development

Build and run locally:

```bash
pip install -r requirements.txt
python app.py
```

Access:

- `http://localhost:5000/`
- `http://localhost:5000/health`

## Docker

Build and run the container locally:

```bash
docker build -t payment-service:local .
docker run -p 5000:5000 payment-service:local
```

## Notes

- `k8s/blue-deployment.yaml` and `k8s/green-deployment.yaml` now include health probes.
- `Dockerfile` now installs dependencies from `requirements.txt`.
- `monitoring.md` provides the Azure-specific monitoring steps.
# project1bluea-and-green
