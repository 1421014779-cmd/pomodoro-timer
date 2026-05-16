@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

title 🍅 番茄时钟

:menu
cls
echo.
echo ========================================
echo           🍅 番茄时钟 🍅
echo ========================================
echo.
echo   已完成番茄数: %pomodoro_count%
echo.
echo   [1] 开始工作  (25分钟)
echo   [2] 开始休息  (5分钟)
echo   [3] 退出
echo.
echo ========================================
echo.
set /p choice="请选择 (1-3): "

if "%choice%"=="1" goto work
if "%choice%"=="2" goto break
if "%choice%"=="3" goto exit
goto menu

:work
cls
echo.
echo ========================================
echo           💼 工作时间 - 专注！
echo ========================================
echo.
echo   按 Ctrl+C 可以暂停
echo.
call :countdown 25
echo.
echo 🎉 工作时间结束！休息一下吧！
echo.
rundll32 user32.dll,MessageBeep
timeout /t 2 >nul
set /a pomodoro_count+=1
echo.
pause
goto break_auto

:break_auto
cls
echo.
echo ========================================
echo           ☕ 休息时间 - 放松！
echo ========================================
echo.
call :countdown 5
echo.
echo 🌅 休息结束！准备好继续工作了吗？
echo.
rundll32 user32.dll,MessageBeep
echo.
pause
goto menu

:break
cls
echo.
echo ========================================
echo           ☕ 休息时间 - 放松！
echo ========================================
echo.
call :countdown 5
echo.
echo 🌅 休息结束！
echo.
rundll32 user32.dll,MessageBeep
echo.
pause
goto menu

:countdown
set /a total=%1*60
:loop
if %total% leq 0 goto end_countdown
set /a mins=%total%/60
set /a secs=%total%%%60
if %secs% lss 10 set secs=0%secs%
if %mins% lss 10 set mins=0%mins%
set /p="  剩余时间: %mins%:%secs%" <nul
ping -n 2 127.0.0.1 >nul
set /p="                     " <nul
set /a total-=1
goto loop
:end_countdown
echo.
goto :eof

:exit
cls
echo.
echo ========================================
echo           👋 再见！
echo ========================================
echo.
echo   今天完成了 %pomodoro_count% 个番茄
echo.
timeout /t 3 >nul
exit /b
