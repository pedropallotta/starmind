@echo off
chcp 65001 >nul
title Starmind - renderizar video
rem Renders the animation frame by frame and produces the video directly (ffmpeg).
rem Requires: Node.js 18+, ffmpeg on the PATH (with NVENC for the GPU option), Edge or Chrome.
cd /d "%~dp0"

where node >nul 2>nul || (echo ERRO: Node.js nao encontrado. Instale em https://nodejs.org & pause & exit /b 1)
where ffmpeg >nul 2>nul || (echo ERRO: ffmpeg nao encontrado no PATH. & pause & exit /b 1)
if not exist node_modules\playwright-core (
  echo Instalando dependencias ^(so na primeira vez^)...
  call npm install --silent || (echo ERRO no npm install. & pause & exit /b 1)
)

echo.
echo === Formato de saida ^(sempre 60 fps^) ===
echo   1 - 4K ^(3840 x 2160, 60 fps^)
echo   2 - Full HD ^(1920 x 1080, 60 fps^)
set "RES=3840x2160" & set "SUF=4k"
set /p R="Escolha [1]: "
if "%R%"=="2" (set "RES=1920x1080" & set "SUF=fullhd")

echo.
echo === Formato ===
echo   1 - MP4 ^(H.265 10 bits^)
echo   2 - WebM ^(AV1 10 bits na GPU / VP9 10 bits na CPU - arquivo menor^)
set "FMT=mp4"
set /p F="Escolha [1]: "
if "%F%"=="2" set "FMT=webm"

echo.
echo === Codificacao ===
echo   1 - GPU NVIDIA ^(NVENC^) - rapido
echo   2 - GPU AMD Radeon ^(AMF^) - rapido
echo   3 - CPU ^(libx265^) - mais lento
set "COD=gpu"
set /p C="Escolha [1]: "
if "%C%"=="2" set "COD=amd"
if "%C%"=="3" set "COD=cpu"

echo.
echo === Imagem 3D ===
echo   1 - GPU ^(placa de video^)
echo   2 - CPU ^(software, muito lento - so sem placa de video^)
set "RND="
set /p G="Escolha [1]: "
if "%G%"=="2" set "RND=--render cpu"

echo.
echo === Legendas na imagem ===
echo   1 - Com legendas
echo   2 - Sem legendas ^(para montar os textos na edicao^)
set "TXT=" & set "TSUF="
set /p T="Escolha [1]: "
if "%T%"=="2" (set "TXT=--sem-textos" & set "TSUF=_sem-legendas")

echo.
echo === Brilho dos satelites ===
echo   1 - Sem reducao de brilho
echo   2 - Reducao de brilho no padrao Starlink ^(12 vezes^)
set "MIT=" & set "MSUF="
set /p M="Escolha [1]: "
if "%M%"=="2" (set "MIT=--mitig" & set "MSUF=_mitigado")

echo.
echo === Ar ===
echo   1 - Tipico ^(nevoa leve^)
echo   2 - Limpo
set "AR=" & set "ASUF="
set /p A="Escolha [1]: "
if "%A%"=="2" (set "AR=--ar limpo" & set "ASUF=_ar-limpo")

set "OUT=%~dp0..\starmind%MSUF%%ASUF%_%SUF%_60fps%TSUF%_%COD%.%FMT%"
echo.
echo Gerando: %OUT%
echo Qualidade: padrao do YouTube ^(teto de 40 Mbps em 4K60, 12 Mbps em 1080p60^)
echo ^(pode levar bastante tempo; nao feche esta janela^)
echo.
node render.mjs --res %RES% --formato %FMT% --codificador %COD% %RND% %TXT% %MIT% %AR% --video "%OUT%"
if errorlevel 1 (echo. & echo A renderizacao falhou. Veja a mensagem acima. & pause & exit /b 1)
echo.
echo Pronto: %OUT%
pause
