@echo off
chcp 65001 >nul
REM ================================================================
REM  PANTHEON -> spletna stran (zagon na racunalniku v podjetju)
REM  Uporabite, ce PANTHEON streznik ni dosegljiv z interneta.
REM  Gesla: kopirajte pantheon\gesla-predloga.txt v pantheon\.env (glej NAVODILA.md).
REM  Lahko ga dodate v Windows "Razporejevalnik opravil" (Task Scheduler).
REM ================================================================
cd /d "%~dp0.."
where node >nul 2>nul || (echo Namestite Node.js: https://nodejs.org & pause & exit /b 1)

node pantheon\sync.mjs --vir api
if errorlevel 1 (echo. & echo Sinhronizacija NI uspela - nic ni bilo spremenjeno. & pause & exit /b 1)

REM Objava na GitHub (ce je mapa git repozitorij)
where git >nul 2>nul && if exist ".git" (
  git add data/products.js slike/izdelki
  git diff --cached --quiet || (git commit -m "Izdelki: posodobitev iz PANTHEON-a" && git push)
)
echo.
echo Koncano.
timeout /t 5 >nul
