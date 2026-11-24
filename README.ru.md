# openload-ui-reflex

[English](README.md) | [Русский](README.ru.md)

Веб-интерфейс OpenLoad на [Reflex 0.11.0](https://reflex.dev/docs/changelog/upgrading/upgrading-to-0-11/).

Этот репозиторий является адаптером и использует HTTP-контракт [`openload-core`](../openload-core). Другой интерфейсный фреймворк требует отдельного репозитория `openload-ui-<framework>`.

## Язык интерфейса

Интерфейс использует английский язык по умолчанию. Нажмите кнопку **RU** в правом верхнем углу для переключения на русский. Нажмите **EN** для возврата к английскому.

Выбор сохраняется в локальном хранилище браузера.

## Единственная связь: `BACKEND_URL`

| | |
|---|---|
| Чтение конфигурации | `openload/core/api/_base.py` |
| Значение по умолчанию | `http://openload-backend:8182` |
| Транспорт | Только REST. Веб-интерфейс не открывает WebSocket к серверу Go |
| Аутентификация | Необязательный токен Bearer через `BACKEND_API_TOKEN` |
| Используемые конечные точки | 27 (`/api/v1/*`) |
| Текущий прогресс | Опрос `/api/v1/runs/:id/progress` по HTTP |

Для замены интерфейса измените ссылку на образ в `openload-core/deployment/`. Сервер изменять не требуется.

## Структура

```
openload/
  pages/        отдельный пакет для каждой страницы; регистрация в pages/__init__.py
  states/       классы rx.State для страниц; регистрация в states/__init__.py
  core/api/     клиенты httpx и сгенерированные транспортные модели
  core/entities/ shared/models/   модели представления и ошибки клиента
  shared/       компоненты, константы, переводы и утилиты
rxconfig.py     конфигурация Reflex: порты и подключаемые модули
ruff.toml       правила проверки и форматирования
tests/          тесты pytest
Dockerfile      отдельный образ; контекст сборки — корень репозитория
```

## Команды

GNU make является основным интерфейсом команд. Для Windows используйте команды PowerShell из таблицы.

| Действие | make | PowerShell |
|---|---|---|
| Установить зависимости | `make install` | `pip install --require-hashes -r requirements-dev.txt` |
| Обновить блокировки | `make lock` | `pip-compile --allow-unsafe --generate-hashes requirements.in -o requirements.txt` |
| Проверить проект | `make verify` | `ruff check . && ruff format --check . && pytest -q` |
| Запустить тесты | `make test` | `pytest -q` |
| Проверить стиль | `make lint` | `ruff check .`, затем `ruff format --check .` |
| Исправить стиль | `make fmt` | `ruff check --fix .`, затем `ruff format .` |
| Запустить среду разработки | `make run` | `reflex run` |
| Собрать образ | `make build` | `docker build -t openload-ui-reflex:local .` |

Проверка использует контракт из соседнего репозитория `openload-core`. Установите `OPENLOAD_CORE_CHECKOUT`, если нужно выбрать другое дерево исходного кода.

## Запуск с сервером

Запускайте интерфейс в проекте Compose из `openload-core`. В этом проекте доступен адрес `BACKEND_URL=http://openload-backend:8182`.

Если оба репозитория находятся в одном каталоге, выполните:

```bash
docker compose -f ../openload-core/docker-compose.yaml \
               -f ../openload-core/docker-compose.dev.yaml up -d --build
```

## Рекомендации участникам

- Не изменяйте сгенерированные файлы `.web/`, `.states/`, `__pycache__/` и `openload/core/api/generated/`.
- После обновления `OPENLOAD_CORE_REF` до объединенной версии сервера выполните `make generate`.
- Фоновые задачи должны вызывать синхронные клиенты httpx через `asyncio.to_thread()`.
- Команда `reflex compile` требует Node.js или Bun. Выполняйте компиляцию в Docker, если они отсутствуют.
- Локальная проверка включает импорт, pytest, Ruff и контроль сгенерированных моделей.
- Используйте Python 3.14. Зафиксированные зависимости содержат хеши. После изменения файла `.in` выполните `make lock`.
- Добавляйте русский перевод в `openload/shared/i18n_ru.py` для каждого нового видимого текста.

## Дополнительные документы

- [Настройка Ruff](RUFF_SETUP.ru.md)
