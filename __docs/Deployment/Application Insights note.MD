## Create Application Insights resource:
```sh
az monitor app-insights component create \
  --app azure-queue-producer-app-insights \
  --location southcentralus \
  --resource-group queue-storage-testing-rg
```

## Get the Instrumentation Key or Connection String:
```sh
az monitor app-insights component show \
  --app azure-queue-producer-app-insights \
  --resource-group queue-storage-testing-rg \
  --query connectionString \
  --output tsv
```

## Configure your Web App to use Application Insights:
```sh
az webapp config appsettings set \
  --resource-group queue-storage-testing-rg \
  --name azure-queue-producer-app \
  --settings APPLICATIONINSIGHTS_CONNECTION_STRING="your-connection-string"
```