// Main Terraform configuration - Azure resources

resource "azurerm_resource_group" "rg" {
	name     = "azurefintech"
	location = "UK South"
}
