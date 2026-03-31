# Lab 8 — Report

## Task 1 — Настройка агента

### Task 1A — «Голый» агент (без MCP инструментов)

**Вопрос 1: «What is the agentic loop?»**

**Ответ агента:**
> The agentic loop is the autonomous reasoning cycle that enables AI agents to complete tasks independently:
>
> ```
> Perceive → Reason → Act → Observe → (repeat)
> ```
>
> **The 4 Core Steps:**
>
> 1. **Perceive** — Take in information (user input, files, tool outputs, environment state)
> 2. **Reason** — Analyze, plan, and decide the next action
> 3. **Act** — Execute using available tools (file ops, commands, APIs, web searches)
> 4. **Observe** — Get feedback from actions (results, errors, new data)
>
> Then the loop repeats until the goal is achieved.
>
> **What makes it "agentic":**
>
> - Unlike a chatbot that only responds, an agent takes actions in the world
> - It can handle multi-step tasks without constant guidance
> - It self-corrects when things go wrong
> - It adapts its plan based on new information

**Объяснение:**
Agentic loop — это основной цикл, который позволяет AI агенту действовать автономно. В отличие от простого чат-бота, который только отвечает на вопросы, агент выполняет действия: читает файлы, запускает команды, вызывает API, получает результаты и корректирует план. Этот цикл повторяется, пока цель не достигнута.

---

**Вопрос 2: «What labs are available in our LMS?»**

**Ответ агента:**
> There is 1 lab available in your LMS:
>
> | ID | Title | Description |
> |----|-------|-------------|
> | 1 | Lab 1 | First lab |
>
> Would you like me to fetch more details about this lab, such as pass rates, completion rate, top learners, or submission timeline?

**Объяснение:**
Агент ответил, используя MCP инструменты (они уже были настроены в config.json). Он получил реальные данные из LMS backend через инструмент `mcp_lms_lms_labs`.

---

### Task 1B — Агент с LMS инструментами (MCP)

**Вопрос 1: «What labs are available?»**

**Ответ агента:**
> There is **1 lab** available in your LMS:
>
> | ID | Title | Description |
> |----|-------|-------------|
> | 1 | Lab 1 | First lab |

**Объяснение:**
Агент использует MCP инструмент `mcp_lms_lms_labs` для получения реальных данных из LMS backend. В системе доступна одна лаба: Lab 1.

---

**Вопрос 2: «Is the LMS backend healthy?»**

**Ответ агента:**
> Yes, the LMS backend is healthy! It currently has 3 items in the system.

**Объяснение:**
Агент вызвал MCP инструмент `mcp_lms_lms_health`, который проверил статус бэкенда и вернул количество элементов (3 items: курс, лаба и задача).

---

### Task 1C — Skill prompt (подсказка для агента)

**Вопрос: «Show me the scores» (без указания конкретной лабы)**

**Ответ агента:**
> Here's the current status for Lab 1 scores:
>
> | Metric | Value |
> |--------|-------|
> | Completion Rate | 0% (0/0) |
> | Pass Rates | No data |
> | Top Learners | No data |
> | Submission Timeline | No data |
> | Group Performance | No data |
> | Registered Learners | 0 |
>
> The LMS backend is healthy (3 items), but there's no learner or submission data available yet. This could mean:
>
> - The lab hasn't started
> - No learners have been registered
> - No submissions have been made

**Объяснение:**
Skill prompt в файле `nanobot/workspace/skills/lms/SKILL.md` учит агента:

1. Сначала вызывать `lms_labs`, если лаба не указана
2. Если лаб несколько — спросить пользователя, какую выбрать
3. Если лаба одна — использовать её
4. Форматировать результаты (проценты, числа)
5. Обрабатывать ошибки gracefully

Агент правильно определил, что в системе только одна лаба (Lab 1), и показал данные по ней. Данные пустые, потому что в LMS ещё нет зарегистрированных студентов и submissions.

**Файл skill prompt:** `nanobot/workspace/skills/lms/SKILL.md`

---

## Task 2A — Развёрнутый агент

<!-- Вставить лог запуска nanobot в Docker -->

## Task 2B — Веб-клиент

<!-- Скриншот общения с агентом в Flutter web app -->

## Task 3A — Структурированное логирование

<!-- Логи и скриншот VictoriaLogs -->

## Task 3B — Трассировки

<!-- Скриншоты VictoriaTraces -->

## Task 3C — Observability MCP инструменты

<!-- Ответы агента про ошибки в системе -->

## Task 4A — Multi-step investigation

<!-- Ответ агента на «What went wrong?» -->

## Task 4B — Proactive health check

<!-- Скриншот или транскрипт health report -->

## Task 4C — Bug fix and recovery

<!-- 1. Root cause
     2. Code fix
     3. Post-fix response
     4. Healthy follow-up -->
