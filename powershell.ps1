New-Item -ItemType Directory -Force SUCCESSFUL, BAD | Out-Null

Get-ChildItem -Path logs -Filter *.txt | ForEach-Object {
    $content = Get-Content -Path $_.FullName -Raw
    if ($content -match "successful") {
        Move-Item -Path $_.FullName -Destination "SUCCESSFUL"
    } else {
        Move-Item -Path $_.FullName -Destination "BAD"
    }
}