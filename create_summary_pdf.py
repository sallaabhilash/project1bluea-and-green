from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

summary = '''Deployment Summary

1. Workspace setup
- Created Terraform config files under terraform/: provider.tf, variables.tf, main.tf, outputs.tf.
- Added Azure provider config and subscription variable for AzureRM.
- Created Flask app in app.py and requirements.txt.
- Created Dockerfile to containerize the Flask service.

2. Azure CLI and subscription
- Verified Azure CLI was authenticated as sallaabhi2026@gmail.com.
- Set Azure CLI active subscription to 98534b96-6d22-49ee-8b3b-eb0dc6c57893.
- Added subscription_id to terraform/variables.tf and configured azurerm provider in terraform/provider.tf.

3. Terraform execution
- Ran terraform init successfully in terraform/.
- terraform plan initially failed due to incorrect CLI argument syntax.
- Plan can now be run correctly from the terraform folder.

4. Docker and application containerization
- Created Dockerfile based on python:3.11.
- Built the Docker image successfully after starting Docker Desktop.
- The service is running in a container named payment-service.
- Port mapping: localhost:5000 -> container 5000.

5. Issues faced and resolutions
- Helm missing error: installed Helm using winget and added ingress-nginx repo.
- AKS cluster unreachable: no AKS clusters found in the subscription, so cluster-based install could not proceed.
- Docker daemon unavailable: Docker Desktop service was stopped; starting Docker Desktop resolved the issue.
- Docker build error in terminal: due to Docker daemon being unavailable initially.

6. Current status
- The Flask payment service container is running successfully.
- Verify by opening http://localhost:5000 and http://localhost:5000/health.

13. Azure DevOps Pipeline
- Added an Azure DevOps pipeline definition to build the Docker image, validate the Python app, publish to Azure Container Registry, and deploy to AKS using the repo's Kubernetes manifests.
- The pipeline is designed to run on main/master and to update the active blue/green deployments with the new image tag.

14. Monitoring
- Added Kubernetes liveness/readiness probes for the /health endpoint.
- Created monitoring guidance for Azure Monitor, Log Analytics, and AKS Container Insights to track service health, container metrics, and deployment status.

15. Alerting
- Added alerting guidance for Azure Monitor to detect pod restarts, container resource spikes, probe failures, and AKS node health issues.
- Included sample queries and recommended alert rule types for proactive incident detection.
'''

c = canvas.Canvas('deployment_summary.pdf', pagesize=letter)
width, height = letter
margin = 72
text = c.beginText(margin, height - margin)
text.setFont('Helvetica', 11)
for line in summary.splitlines():
    text.textLine(line)
c.drawText(text)
c.showPage()
c.save()
print('deployment_summary.pdf created')
