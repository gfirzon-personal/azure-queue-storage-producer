You do not need to set Oryx-specific app settings for most Python web apps deployed to Azure App Service, as Oryx (the build engine) automatically detects and builds your app if you include a requirements.txt or setup.py in your zip package.

However, you may want to set the following app settings for better control:

SCM_DO_BUILD_DURING_DEPLOYMENT=true (to trigger Oryx build during deployment)
PYTHON_VERSION=3.11 (to specify Python version, if needed)
WEBSITES_ENABLE_APP_SERVICE_STORAGE=true (default, enables persistent storage)
Set these with:

```sh
az webapp config appsettings set --resource-group queue-storage-testing-rg --name azure-queue-producer-app --settings SCM_DO_BUILD_DURING_DEPLOYMENT=true
```