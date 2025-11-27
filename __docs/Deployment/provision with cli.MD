# Create resource group
az group create --name <YourResourceGroup> --location <AzureRegion>

# Create app service plan (Linux)
az appservice plan create --name <YourAppServicePlan> --resource-group <YourResourceGroup> --sku B1 --is-linux

# Create web app
az webapp create --resource-group <YourResourceGroup> --plan <YourAppServicePlan> --name <YourWebAppName> --runtime "PYTHON|3.13"