$inputFile = Read-Host "please input requirements file path (default: requirements.txt)"
if (-not $inputFile) {
    $inputFile = "requirements.txt"
}
$outputDir = Read-Host "please input output directory (default: downloads)"
if (-not $outputDir) {
    $outputDir = "downloads"
}

Write-Host "launching download script..." -ForegroundColor Green
python ./main.py $inputFile $outputDir

Write-Host "python script executed." -ForegroundColor Green
Write-Host "press enter to exit" -ForegroundColor Green
[void]$host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")