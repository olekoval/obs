# Створення середовища Poetry у каталозі проєкту

Інструкція для Poetry 2.x. Залежності описуються за стандартом PEP 621 у секції `[project]`.

## 1. Ініціалізація проєкту

```bash
poetry init
poetry config virtualenvs.in-project true --local
```

- `poetry init` створює файл `pyproject.toml` (інтерактивно).
- `poetry config virtualenvs.in-project true --local` вказує Poetry створювати віртуальне середовище в каталозі проєкту (`.venv`). Налаштування записується у файл `poetry.toml` поруч із `pyproject.toml`. Цей файл варто додати в git, щоб поведінка була однаковою на всіх машинах.

## 2. Режим «не пакет» (`package-mode = false`)

Параметр `package-mode = false` вказує Poetry, що поточний проєкт — це самостійний застосунок або набір скриптів, а не пакет, який потрібно збирати чи публікувати. Poetry лише керуватиме залежностями та середовищем.

Додайте секцію `[tool.poetry]` у **вже наявний** `pyproject.toml`. Не дублюйте її та не розміщуйте вище за ключі `[project]`: усе, що стоїть під заголовком таблиці, належить саме цій таблиці.

Приклад правильного `pyproject.toml`:

```toml
[project]
name = "my-project"
version = "0.1.0"
description = ""
authors = [
    {name = "Your Name", email = "you@example.com"}
]
readme = "README.md"
requires-python = ">=3.12,<4.0"
dependencies = []

[tool.poetry]
package-mode = false

[build-system]
requires = ["poetry-core>=2.0.0,<3.0.0"]
build-backend = "poetry.core.masonry.api"
```

Важливо:

- `requires-python` і `dependencies` мають залишатися у `[project]`, тобто стояти **до** заголовка `[tool.poetry]`.
- У `build-backend` пишеться `poetry.core.masonry.api` (з крапкою між `poetry` і `core`).
- Старий формат Poetry 1.x (`[tool.poetry.dependencies]` із `python = "^3.12"`) не змішуйте з форматом `[project]`.

## 3. Додавання пакетів

```bash
poetry add polars
```

Poetry запише пакет у `[project].dependencies`.

Пакети для розробки (тести, лінтери) додаються в окрему групу:

```bash
poetry add --group dev pytest ruff
```

## 4. Створення середовища

Poetry створює `.venv` не під час `poetry init` чи `poetry config`, а під час першої команди, яка потребує середовища:

- `poetry install` — створює `.venv` і встановлює залежності з `pyproject.toml`;
- `poetry add <пакет>` — створює `.venv` і додає бібліотеку;
- `poetry env use python` — явно створює порожнє середовище.

## 5. Перевірка

```bash
poetry check
poetry env info
```

- `poetry check` перевіряє коректність `pyproject.toml`.
- `poetry env info` показує розташування та параметри середовища.

## 6. Запуск коду

```bash
poetry run python script.py
```

Або активуйте середовище вручну:

- Linux / macOS: `source .venv/bin/activate`
- Windows (PowerShell): `.venv\Scripts\Activate.ps1`
