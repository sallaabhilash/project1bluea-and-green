kubectl patch service payment-service -p '{"spec":{"selector":{"app":"payment-service","track":"green"}}}'
Write-Host "Traffic switched to green deployment."
