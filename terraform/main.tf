terraform {
  required_version = ">= 1.6"
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 4.0"
    }
  }
}
provider "azurerm" {
  features {}
  subscription_id = var.subscription_id
}
variable "subscription_id" { type = string }
variable "storage_name" { type = string }
variable "location" {
  type    = string
  default = "uksouth"
}
resource "azurerm_resource_group" "recovery" {
  name     = "rg-recovery-reference"
  location = var.location
}
resource "azurerm_storage_account" "recovery" {
  name                            = var.storage_name
  resource_group_name             = azurerm_resource_group.recovery.name
  location                        = azurerm_resource_group.recovery.location
  account_tier                    = "Standard"
  account_replication_type        = "RAGRS"
  min_tls_version                 = "TLS1_2"
  https_traffic_only_enabled      = true
  public_network_access_enabled   = false
  shared_access_key_enabled       = false
  allow_nested_items_to_be_public = false
  blob_properties {
    versioning_enabled = true
    delete_retention_policy {
      days = 30
    }
    container_delete_retention_policy {
      days = 30
    }
  }
}
output "storage_id" { value = azurerm_storage_account.recovery.id }
