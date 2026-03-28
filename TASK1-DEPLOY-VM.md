# 🚀 Task 1 — Развёртывание на VM (ПОШАГОВАЯ ИНСТРУКЦИЯ)

## ⚠️ ВАЖНО

Авточекер проверяет файлы **на VM** (10.93.26.47), а не локально.  
Файлы уже закоммичены в ветку `task1-setup`. Нужно перенести их на VM.

---

## 📋 Шаг 1: Открой PowerShell или терминал на Windows

Нажми `Win + R`, введи `powershell`, нажми Enter.

---

## 📋 Шаг 2: Перейди в директорию проекта

```powershell
cd C:\Users\user\se-toolkit-lab-8
```

---

## 📋 Шаг 3: Скопируй config.json на VM

Выполни команду (вставь пароль от VM когда попросит):

```powershell
scp nanobot\config.json root@10.93.26.47:~/se-toolkit-lab-8/nanobot/
```

**Пароль:** введи пароль от VM (root@10.93.26.47)

---

## 📋 Шаг 4: Подключись к VM

```powershell
ssh root@10.93.26.47
```

Введи пароль от VM.

---

## 📋 Шаг 5: На VM — обнови код из GitHub

```bash
cd ~/se-toolkit-lab-8
git pull origin task1-setup
```

---

## 📋 Шаг 6: На VM — проверь файлы

```bash
ls -la nanobot/
```

**Должно быть:**
- `pyproject.toml` ✅
- `config.json` ✅
- `workspace/` ✅
- `workspace/skills/lms/SKILL.md` ✅

---

## 📋 Шаг 7: На VM — установи зависимости

```bash
cd nanobot
uv sync
```

---

## 📋 Шаг 8: На VM — протестируй агента

```bash
uv run nanobot agent --logs --session final-test -c ./config.json -m "What labs are available?"
```

**Ожидаемый ответ:**
```
🐈 nanobot
There is 1 lab available in your LMS:

| ID | Title | Description |
|----|-------|-------------|
| 1  | Lab 1 | First lab   |
```

---

## 📋 Шаг 9: На VM — проверь skill prompt

```bash
uv run nanobot agent --logs --session skill-test -c ./config.json -m "Show me the scores"
```

**Ожидаемый ответ:**
Агент должен показать данные по Lab 1 (Completion Rate, Pass Rates, etc.)

---

## 📋 Шаг 10: Выйди из VM

```bash
exit
```

---

## ✅ Проверка перед запуском авточекера

Убедись, что на VM есть все файлы:

```bash
ssh root@10.93.26.47 "ls -la ~/se-toolkit-lab-8/nanobot/pyproject.toml ~/se-toolkit-lab-8/nanobot/config.json ~/se-toolkit-lab-8/nanobot/workspace/skills/lms/SKILL.md"
```

---

## 🐛 Если что-то не работает

### Ошибка: "missing: nanobot/pyproject.toml"
```bash
# На VM:
cd ~/se-toolkit-lab-8
git pull origin task1-setup
```

### Ошибка: "missing: nanobot/config.json"
```powershell
# На Windows:
scp nanobot\config.json root@10.93.26.47:~/se-toolkit-lab-8/nanobot/
```

### Ошибка: "missing: nanobot-ai dependency"
```bash
# На VM:
cd nanobot
cat pyproject.toml
# Должно быть: nanobot-ai = { url = "https://github.com/HKUDS/nanobot/archive/..." }
```

### Ошибка: "missing: lms MCP server in config.json"
```bash
# На VM:
cat nanobot/config.json | grep -A 10 "mcpServers"
# Должно быть: "lms": { "command": "python", "args": ["-m", "mcp_lms"] }
```

---

## 📞 Если всё ещё не работает

1. Проверь, что VM доступна: `ping 10.93.26.47`
2. Проверь, что Docker сервисы запущены на VM:
   ```bash
   ssh root@10.93.26.47 "docker compose --env-file ~/se-toolkit-lab-8/.env.docker.secret ps"
   ```
3. Проверь Qwen API:
   ```bash
   ssh root@10.93.26.47 "curl -s http://localhost:42005/v1/models -H 'Authorization: Bearer qwen-test-api-key'"
   ```
