@echo off
chcp 65001 >nul 2>&1

echo.
echo ============================================
echo   Build EXE - Proofreading Tool
echo ============================================
echo.

python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found. Please install Python first.
    pause
    exit /b 1
)

echo [1/3] Checking PyInstaller...
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo       Installing PyInstaller...
    pip install pyinstaller
    if errorlevel 1 (
        echo [ERROR] Failed to install PyInstaller
        pause
        exit /b 1
    )
)
echo       PyInstaller OK

echo [2/3] Checking dependencies...
pip install -r requirements.txt
echo       Dependencies OK

echo [3/3] Building EXE, please wait 2-3 minutes...
echo.

pyinstaller --noconfirm --onedir --console --name "ProofreadTool" --add-data "templates;templates" --add-data "static;static" --add-data "lib;lib" --hidden-import "lib.docx_parser" --hidden-import "lib.wechat_fetcher" --hidden-import "lib.text_processor" --hidden-import "lib.aligner" --hidden-import "lib.differ" launcher.py

if errorlevel 1 (
    echo.
    echo [ERROR] Build failed. Check error messages above.
    pause
    exit /b 1
)

if not exist "dist\ProofreadTool\uploads" mkdir "dist\ProofreadTool\uploads"

echo.
echo ============================================
echo   BUILD SUCCESS!
echo ============================================
echo.
echo   Output: dist\ProofreadTool\
echo.
echo   How to use:
echo   1. Copy the entire "dist\ProofreadTool" folder
echo   2. Double-click "ProofreadTool.exe" inside it
echo   3. Browser will open automatically
echo.
echo   To share: zip the "dist\ProofreadTool" folder
echo   and send to others
echo.
pause
