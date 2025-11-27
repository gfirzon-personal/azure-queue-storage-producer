### Powershell to create zip archive
#### Note: add app.zip to .gitignote
```sh
Compress-Archive -Path src,requirements.txt -DestinationPath app.zip

Compress-Archive -Path src\*,requirements.txt -DestinationPath app.zip -Exclude *__pycache__*
```