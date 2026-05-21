$ErrorActionPreference = "Stop"

$python = ".\.venv\Scripts\python.exe"
if (-not (Test-Path $python)) {
    Write-Host "Environnement virtuel introuvable. Creez-le puis installez les dependances :" -ForegroundColor Yellow
    Write-Host "python -m venv .venv"
    Write-Host ".venv\Scripts\Activate.ps1"
    Write-Host "pip install -r requirements.txt"
    exit 1
}

$scenes = @(
    "SimplexIntroScene",
    "SimplexWhyScene",
    "StandardFormScene",
    "FirstTableauScene",
    "PivotChoiceScene",
    "RowOperationsScene",
    "OptimalityScene",
    "ConclusionScene"
)

foreach ($scene in $scenes) {
    Write-Host "Rendu de $scene ..." -ForegroundColor Cyan
    & $python -m manim -pqh simplex_video.py $scene
}

Write-Host "Rendu termine." -ForegroundColor Green
