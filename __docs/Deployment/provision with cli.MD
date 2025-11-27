# Create resource group
```sh
az group create --name <YourResourceGroup> --location <AzureRegion>
```

# Create app service plan (Linux)
```sh
az appservice plan create --name <YourAppServicePlan> --resource-group <YourResourceGroup> --sku B1 --is-linux
```

# Create web app
```sh
az webapp create --resource-group <YourResourceGroup> --plan <YourAppServicePlan> --name <YourWebAppName> --runtime "PYTHON|3.13"
```
______________________________________________________________
# Deploy zip package
```sh
az webapp deploy --resource-group <YourResourceGroup> --name <YourWebAppName> --src-path <path-to-your-zip-file>
```