Write-Host "Build started..." -ForegroundColor Green

# Remove old app.zip if it exists
if (Test-Path app.zip) { Remove-Item app.zip -Force }
Write-Host "Remove old app.zip if it exists..." -ForegroundColor Yellow

Start-Sleep -Seconds 3

# Create temp folder if it doesn't exist
New-Item -ItemType Directory -Force -Path temp_zip | Out-Null

# Copy all files and folders from src, excluding __pycache__, preserving structure
Get-ChildItem -Path src -Recurse | Where-Object { $_.PSIsContainer -eq $true -and $_.Name -eq '__pycache__' } | Remove-Item -Recurse -Force
Copy-Item src\* temp_zip\ -Recurse

Copy-Item requirements.txt temp_zip\

Compress-Archive -Path temp_zip\* -DestinationPath app.zip

Remove-Item temp_zip -Recurse -Force

Write-Host "Build completed. Created app.zip" -ForegroundColor Green

# .\buildzip.ps1