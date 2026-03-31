@echo off
REM Скрипт для копирования файлов Task 1 на VM
REM Запусти этот файл двойным кликом

echo =====================================================
echo Копирование файлов Task 1 на VM (10.93.26.47)
echo =====================================================
echo.

REM Проверка, что мы в директории проекта
if not exist "nanobot\config.json" (
    echo ОШИБКА: Запусти этот скрипт из корня se-toolkit-lab-8
    pause
    exit /b 1
)

echo Шаг 1: Копируем config.json на VM...
echo.

REM Копирование config.json
scp -o StrictHostKeyChecking=no nanobot\config.json root@10.93.26.47:~/se-toolkit-lab-8/nanobot/

if %ERRORLEVEL% neq 0 (
    echo.
    echo ОШИБКА копирования! Проверь:
    echo 1. Подключен ли ты к интернету
    echo 2. Доступна ли VM (10.93.26.47)
    echo 3. Правильный ли пароль от VM
    pause
    exit /b 1
)

echo.
echo Шаг 2: Копируем .env.docker.secret на VM (если есть)...
echo.

if exist ".env.docker.secret" (
    scp -o StrictHostKeyChecking=no .env.docker.secret root@10.93.26.47:~/se-toolkit-lab-8/
) else (
    echo .env.docker.secret не найден, пропускаем...
)

echo.
echo =====================================================
echo Готово! Файлы скопированы.
echo =====================================================
echo.
echo Теперь подключись к VM и проверь:
echo   ssh root@10.93.26.47
echo   cd ~/se-toolkit-lab-8
echo   ls -la nanobot/config.json
echo.
pause
