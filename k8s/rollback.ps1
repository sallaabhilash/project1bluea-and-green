kubectl patch service payment-service -p '{"spec":{"selector":{"app":"payment-service","track":"blue"}}}'
Write-Host "Traffic rolled back to blue deployment."
