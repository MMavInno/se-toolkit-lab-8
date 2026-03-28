#!/bin/bash
# Скрипт для настройки Task 1 на VM
# Запусти после подключения к VM: bash ~/se-toolkit-lab-8/scripts/setup-task1-on-vm.sh

set -e

echo "====================================================="
echo "Настройка Task 1 на VM"
echo "====================================================="
echo ""

cd ~/se-toolkit-lab-8

echo "Шаг 1: Проверка директории nanobot/..."
if [ ! -d "nanobot" ]; then
    echo "ОШИБКА: nanobot/ не существует!"
    exit 1
fi
echo "OK: nanobot/ существует"
echo ""

echo "Шаг 2: Проверка pyproject.toml..."
if [ ! -f "nanobot/pyproject.toml" ]; then
    echo "ОШИБКА: nanobot/pyproject.toml не найден!"
    exit 1
fi
echo "OK: pyproject.toml существует"
echo ""

echo "Шаг 3: Проверка config.json..."
if [ ! -f "nanobot/config.json" ]; then
    echo "ОШИБКА: nanobot/config.json не найден!"
    echo "Скопируй файл с локальной машины:"
    echo "  scp nanobot/config.json root@10.93.26.47:~/se-toolkit-lab-8/nanobot/"
    exit 1
fi
echo "OK: config.json существует"
echo ""

echo "Шаг 4: Проверка skill prompt..."
if [ ! -f "nanobot/workspace/skills/lms/SKILL.md" ]; then
    echo "ОШИБКА: SKILL.md не найден!"
    exit 1
fi
echo "OK: SKILL.md существует"
echo ""

echo "Шаг 5: Проверка зависимостей..."
cd nanobot
if ! uv sync --frozen 2>/dev/null; then
    echo "Установка зависимостей..."
    uv sync
fi
echo "OK: Зависимости установлены"
echo ""

echo "Шаг 6: Тест агента..."
echo "Запуск: uv run nanobot agent --logs --session vm-test -c ./config.json -m 'What labs are available?'"
echo ""
uv run nanobot agent --logs --session vm-test -c ./config.json -m "What labs are available?" 2>&1 | head -30

echo ""
echo "====================================================="
echo "Готово! Task 1 настроен."
echo "====================================================="
