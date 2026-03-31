# Инструкция для развёртывания Task 1 на VM

## Шаг 1: Подключись к VM

```bash
ssh root@10.93.26.47
# Введи пароль
```

## Шаг 2: Перейди в проект и обнови код

```bash
cd ~/se-toolkit-lab-8
git pull origin task1-setup
```

## Шаг 3: Проверь, что файлы nanobot/ существуют

```bash
ls -la nanobot/
# Должны быть: pyproject.toml, main.py, workspace/
```

## Шаг 4: Создай config.json

Создай файл `nanobot/config.json` со следующим содержимым:

```bash
cat > nanobot/config.json << 'EOF'
{
  "agents": {
    "defaults": {
      "workspace": "./workspace",
      "model": "coder-model",
      "provider": "custom",
      "maxTokens": 8192,
      "contextWindowTokens": 65536,
      "temperature": 0.1,
      "maxToolIterations": 40,
      "reasoningEffort": null,
      "timezone": "UTC"
    }
  },
  "channels": {
    "sendProgress": true,
    "sendToolHints": false,
    "sendMaxRetries": 3
  },
  "providers": {
    "custom": {
      "apiKey": "qwen-test-api-key",
      "apiBase": "http://localhost:42005/v1",
      "extraHeaders": null
    }
  },
  "gateway": {
    "host": "0.0.0.0",
    "port": 18790,
    "heartbeat": {
      "enabled": true,
      "intervalS": 1800,
      "keepRecentMessages": 8
    }
  },
  "tools": {
    "web": {
      "proxy": null,
      "search": {
        "provider": "brave",
        "apiKey": "",
        "baseUrl": "",
        "maxResults": 5
      }
    },
    "exec": {
      "enable": true,
      "timeout": 60,
      "pathAppend": ""
    },
    "restrictToWorkspace": false,
    "mcpServers": {
      "lms": {
        "command": "python",
        "args": ["-m", "mcp_lms"],
        "env": {
          "NANOBOT_LMS_BACKEND_URL": "http://localhost:42002",
          "NANOBOT_LMS_API_KEY": "lab-8-test-api-key"
        }
      }
    }
  }
}
EOF
```

## Шаг 5: Проверь config.json

```bash
cat nanobot/config.json | head -20
```

## Шаг 6: Запусти тест агента

```bash
cd nanobot
uv run nanobot agent --logs --session test -c ./config.json -m "What labs are available?"
```

**Ожидаемый результат:**
```
There is 1 lab available in your LMS:
ID | Title | Description
1  | Lab 1 | First lab
```

## Шаг 7: Проверь skill prompt

```bash
cat nanobot/workspace/skills/lms/SKILL.md | head -10
```

**Ожидаемый результат:**
```md
---
name: lms
description: Use LMS MCP tools for live course data
always: true
---
```

## Шаг 8: Проверка перед авточекером

```bash
# Проверка файлов
ls -la nanobot/pyproject.toml
ls -la nanobot/config.json
ls -la nanobot/workspace/skills/lms/SKILL.md

# Проверка зависимостей в pyproject.toml
grep "nanobot-ai" nanobot/pyproject.toml
grep "mcp-lms" nanobot/pyproject.toml
```

## Если что-то не работает

1. **Ошибка "missing: nanobot-ai dependency"** — проверь `nanobot/pyproject.toml`, должны быть строки:
   ```toml
   [tool.uv.sources]
   nanobot-ai = { url = "https://github.com/HKUDS/nanobot/archive/e7d371ec1e6531b28898ec2c869ef338e8dd46ec.zip" }
   ```

2. **Ошибка "missing: lms MCP server in config.json"** — проверь секцию `tools.mcpServers` в `config.json`

3. **Ошибка LLM** — проверь, что Qwen API работает:
   ```bash
   curl -s http://localhost:42005/v1/models -H "Authorization: Bearer qwen-test-api-key" | head -c 100
   ```
