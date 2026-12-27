@echo off
cd /d "%~dp0"
echo Baixando Natural Earth Admin-1 v5.1.1...
curl.exe --fail --location --retry 2 --output "admin1.geojson.part" "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/v5.1.1/geojson/ne_10m_admin_1_states_provinces.geojson"
if errorlevel 1 (
  echo Falha no download. Verifique a internet e tente novamente.
  pause
  exit /b 1
)
move /y "admin1.geojson.part" "admin1.geojson" >nul
if errorlevel 1 (
  echo Nao foi possivel salvar a base.
  pause
  exit /b 1
)
echo Base salva em admin1.geojson. Abra index.html e importe o arquivo se necessario.
pause
