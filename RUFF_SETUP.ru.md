# Настройка качества кода Python с Ruff

[English](RUFF_SETUP.md) | [Русский](RUFF_SETUP.ru.md)

Проект использует **Ruff** для проверки и форматирования кода Python.

## Назначение Ruff

Ruff объединяет линтер и форматировщик Python. Он написан на Rust и заменяет несколько инструментов, включая Pyflakes, isort и pyupgrade.

- Работает значительно быстрее традиционных линтеров Python.
- Поддерживает более 500 типов правил.
- Автоматически исправляет большинство проблем.
- Работает без настройки и поддерживает конфигурацию в `ruff.toml`.

## Установка

### Зависимости проекта

```bash
cd openload-ui-reflex
pip install --require-hashes -r requirements-dev.txt
```

### Отдельная установка Ruff

```bash
pip install ruff>=0.4.0
```

Используйте зафиксированные зависимости проекта для одинаковых результатов проверки.

## Использование

### Проверка без изменений

**Windows**:

```bash
fix-python.bat --check
```

**macOS и Linux**:

```bash
./fix-python.sh --check
```

**Непосредственный вызов Ruff**:

```bash
ruff check openload/ --config ruff.toml
```

### Автоматическое исправление

**Windows**:

```bash
fix-python.bat
```

**macOS и Linux**:

```bash
./fix-python.sh
```

**Непосредственный вызов Ruff**:

```bash
ruff check openload/ --config ruff.toml --fix
ruff format openload/ --config ruff.toml
```

## Наборы правил

Конфигурация `ruff.toml` включает следующие наборы:

| Код | Категория | Назначение |
|---|---|---|
| E, W | pycodestyle | Стиль и форматирование |
| F | Pyflakes | Неопределенные имена и неиспользуемые импорты |
| I | isort | Порядок и группировка импортов |
| N | pep8-naming | Соглашения об именах |
| UP | pyupgrade | Устаревшие конструкции Python |
| B | flake8-bugbear | Распространенные ошибки |
| C4 | flake8-comprehensions | Упрощение генераторов коллекций |
| SIM | flake8-simplify | Упрощение кода |
| RUF | Правила Ruff | Дополнительные правила авторов Ruff |

## Конфигурация

Файл `ruff.toml` задает:

- длину строки 120 символов;
- двойные кавычки;
- исключения `.venv`, `__pycache__`, `.web` и `.states`;
- исключения отдельных правил для Reflex и Pydantic;
- исключение предупреждений о неоднозначных символах в русском словаре переводов.

Не отключайте правила для всего проекта без необходимости. Используйте исключения для отдельных файлов или строк.

## Pre-commit

Установите необязательную интеграцию pre-commit:

```bash
pip install pre-commit
pre-commit install
```

Запустите проверку всех файлов вручную:

```bash
pre-commit run --all-files
```

При необходимости пропустите проверки для одного коммита:

```bash
git commit --no-verify
```

Не используйте `--no-verify` для постоянного обхода проверок.

## Распространенные проблемы

**E501: строка слишком длинная**

Выполните `ruff format`. При необходимости упростите логику кода.

**F401: неиспользуемый импорт**

Удалите импорт. Для открытого API добавьте имя в `__all__`.

**N806: имя переменной должно быть строчным**

Переименуйте переменную по соглашениям Python.

**Нужно сохранить исключение из правила**

Добавьте комментарий `# noqa: RULE_CODE` к соответствующей строке.

```python
def my_var():  # noqa: N802
    """Имя сохранено для совместимости."""
    pass
```

## Интеграция с редакторами

### VS Code

Добавьте в `.vscode/settings.json`:

```json
{
  "[python]": {
    "editor.defaultFormatter": "charliermarsh.ruff",
    "editor.formatOnSave": true,
    "editor.codeActionsOnSave": {
      "source.fixAll": "explicit"
    }
  }
}
```

Установите расширение **Ruff** от Astral.

### PyCharm

1. Установите модуль Ruff через Settings → Plugins.
2. Включите проверку при сохранении через Settings → Tools → Ruff.

## Разработка с ИИ

После генерации кода выполните `fix-python.bat` или `fix-python.sh`. Перед коммитом выполните `make verify`. Исправьте найденные проблемы до создания запроса на слияние.

## Ресурсы

- [Документация Ruff](https://docs.astral.sh/ruff/)
- [Справочник правил](https://docs.astral.sh/ruff/rules/)
- [Руководство по конфигурации](https://docs.astral.sh/ruff/configuration/)
