# Monitoring

## Overview
This project uses Kubernetes deployments for the Flask payment service. Monitoring should focus on:
- Kubernetes health probes for the `/health` endpoint
- AKS Container Insights and Azure Monitor for cluster and container telemetry
- Log Analytics for container logs and alerting

## Kubernetes health checks
The blue and green deployments now include:
- `readinessProbe` to ensure the container is ready before traffic is routed
- `livenessProbe` to restart unhealthy pods

The service exposes `/health` in `app.py`, which returns `OK`.

## Azure Monitor and AKS Container Insights
1. Create or reuse a Log Analytics workspace.
2. Enable AKS monitoring:
   ```bash
   az aks enable-addons \
     --resource-group <AKS_RESOURCE_GROUP> \
     --name <AKS_CLUSTER_NAME> \
     --addons monitoring \
     --workspace-resource-id <LOG_ANALYTICS_WORKSPACE_ID>
   ```
3. Verify container insights are enabled:
   ```bash
   az aks show --resource-group <AKS_RESOURCE_GROUP> --name <AKS_CLUSTER_NAME> --query addonProfiles
   ```

## Recommended monitoring checks
- Pod health and restart counts
- Deployment rollout status
- CPU and memory usage for containers
- Network and request latency
- Log Analytics queries for `kube_pod_container_status_restarts_total`

## Alerting
Create alerts in Azure Monitor for:
- Pod restart spikes
- Container CPU or memory over threshold
- Liveness/readiness probe failures
- AKS node health issues

### Example Log Analytics query
Use this query to detect pod restarts in the cluster:
```kusto
KubePodInventory
| where ClusterName == "<AKS_CLUSTER_NAME>"
| where ContainerRestartCount > 0
| summarize Restarts = max(ContainerRestartCount) by PodName, Namespace, ContainerName
| where Restarts > 0
```

### Recommended alert rules
- Metric alert on `kube_pod_container_status_restarts_total` for restarts
- Metric alert on container CPU and memory percentage thresholds
- Log alert for `KubePodInventory` restart events
- Log alert for probe failures using `KubePodInventory` or `ContainerLog`

### How to configure
1. In Azure Monitor, create a new alert rule.
2. Select scope: AKS cluster or Log Analytics workspace.
3. Choose a signal: metric or log query.
4. Define threshold and evaluation frequency.
5. Add action groups for email, Teams, or webhook notifications.

## Next steps
- Add Application Insights if you want request-level telemetry for the Flask app.
- Use Azure Dashboard or Workbooks to visualize container metrics and health trends.
