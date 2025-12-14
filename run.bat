@echo off
chcp 65001 > nul
title 🏥 نظام إدارة العيادة الطبية
color 0A

echo ========================================
echo 🏥 نظام إدارة العيادة الطبية
echo 📍 يعمل على: http://localhost:5000
echo ========================================

:: التحقق من Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python غير مثبت!
    pause
    exit /b 1
)

echo.
echo 🚀 تشغيل النظام...
echo.
echo ⚠️ لا تغلق هذه النافذة!
echo 📍 افتح المتصفح على: http://localhost:5000
echo.

python run.py

if errorlevel 1 pause
