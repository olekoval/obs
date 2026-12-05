# Віртуальне середовище Poetry у каталозі проєкту (Windows 11, cmd)

Покроковий алгоритм для **Poetry 2.x** (актуальна гілка — 2.4.x; перевірте свою версію командою `poetry --version`).

- **Проєкт:** `E:\statistic_stata`
- **ОС:** Windows 11, звичайний командний рядок (`cmd.exe`)
- **Мета:** середовище `.venv` лежить **усередині проєкту**, а не в глобальному кеші Poetry (`%LOCALAPPDATA%\pypoetry\Cache\virtualenvs`)
- **Режим:** проєкт **не є пакетом/модулем** (`package-mode = false`) — Poetry керує лише залежностями

---

## Крок 0. Перевірка передумов


> Не встановлюйте Poetry всередину віртуального середовища проєкту.

---

## Крок 1. Перейти в каталог проєкту

```bat
cd /d E:\statistic_stata
```

Ключ `/d` потрібен, щоб одночасно змінити диск (з `C:` на `E:`).

Якщо каталогу ще немає:

```bat
mkdir E:\statistic_stata
cd /d E:\statistic_stata
```

---

## Крок 2. Увімкнути режим «середовище в проєкті» (локально)

```bat
poetry config virtualenvs.in-project true --local
```

Прапорець `--local` записує налаштування лише для цього проєкту — у файл `poetry.toml`, що з'явиться в `E:\statistic_stata`:

```toml
[virtualenvs]
in-project = true
```

Глобальні налаштування Poetry при цьому **не змінюються**.

---

## Крок 3. Створити `pyproject.toml` (шаблон без залежностей)

Скопіюйте файл-шаблон `pyproject.toml` у `E:\statistic_stata`, наприклад (шлях до шаблону підставте свій):

```bat
copy "C:\Users\<ім'я>\Downloads\pyproject.toml" E:\statistic_stata\pyproject.toml
```

Ключові моменти шаблону:

```toml
[project]
name = "statistic-stata"
version = "0.1.0"
description = "Статистичний аналіз даних Stata"
requires-python = ">=3.12,<4.0"
dependencies = []

[tool.poetry]
package-mode = false
```

- `package-mode = false` — проєкт не є пакетом: Poetry не збирає його і не встановлює «корінь» проєкту.
- `dependencies = []` — залежностей немає.
- `[build-system]` не потрібен.

Альтернатива — згенерувати файл інтерактивно (`poetry init`) і потім вручну додати `package-mode = false` у `[tool.poetry]`.

---

## Крок 4. Вибрати інтерпретатор Python для середовища

Оберіть один варіант:

```bat
:: поточний python з PATH
poetry env use python

:: за повним шляхом
poetry env use "C:\Users\<ім'я>\AppData\Local\Programs\Python\Python312\python.exe"
```

Вибір конкретної версії через `py` launcher (для інтерактивного cmd; у `.bat`-файлі `%i` замініть на `%%i`):

```bat
for /f "delims=" %i in ('py -3.12 -c "import sys; print(sys.executable)"') do poetry env use "%i"
```

Версія Python має задовольняти `requires-python` у `pyproject.toml`.

---

## Крок 5. Створити середовище та lock-файл

```bat
poetry install
```

Результат у `E:\statistic_stata`:

```
E:\statistic_stata\
├── .venv\              <- віртуальне середовище
├── poetry.lock         <- зафіксовані версії
├── poetry.toml         <- локальні налаштування Poetry
└── pyproject.toml
```

> Навіть без залежностей `poetry install` створить `.venv` і `poetry.lock`. Якщо `.venv` не з'явилась — див. розділ «Типові проблеми».

---

## Крок 6. Перевірити, що середовище саме в проєкті

```bat
poetry env info --path
```

Очікуваний вивід:

```
E:\statistic_stata\.venv
```

Докладніше: `poetry env info`.

---

## Крок 7. Активувати середовище

У Poetry 2.x команда `poetry shell` більше не входить у ядро. Використовуйте одне з:

**Варіант А — напряму (рекомендовано для cmd):**

```bat
.venv\Scripts\activate.bat
```

Після активації на початку рядка з'явиться `(statistic-stata)` або `(.venv)`.

**Варіант Б — через Poetry (інтерактивний cmd):**

```bat
for /f "delims=" %i in ('poetry env activate') do %i
```

**Варіант В — без активації (одноразові команди):**

```bat
poetry run python script.py
poetry run python --version
```

Вихід із середовища:

```bat
deactivate
```

---

## Крок 8. Додавання залежностей

```bat
poetry add pandas statsmodels
poetry add --group dev pytest ruff
```

Після цього `pyproject.toml` і `poetry.lock` оновляться автоматично, пакети встановляться в `.venv`.

Відновлення середовища на іншому ПК за наявного `poetry.lock`:

```bat
poetry install
```

---

## Крок 9. Налаштувати `.gitignore`

```bat
echo .venv/>> .gitignore
```

Файли `pyproject.toml` та `poetry.lock` — **коміть**. `poetry.toml` комітити за бажанням (там лише `in-project = true`).

---

## Крок 10. Підключити середовище в IDE

- **VS Code:** `Ctrl+Shift+P` → *Python: Select Interpreter* → `E:\statistic_stata\.venv\Scripts\python.exe` (зазвичай підхоплюється автоматично).
- **PyCharm:** *Settings → Project → Python Interpreter → Add Interpreter → Existing* → той самий шлях.

---

## Типові проблеми

| Проблема | Рішення |
|---|---|
| Середовище створилось у глобальному кеші, а не в `.venv` | `poetry env remove --all`, перевірте налаштування (`poetry config virtualenvs.in-project --local`), потім `poetry env use ...` і `poetry install` |
| `poetry` не розпізнається | Додайте у `PATH` каталог встановлення (для pipx — `%USERPROFILE%\.local\bin`), виконайте `python -m pipx ensurepath` і перезапустіть cmd |
| Помилка вибору Python | Версія інтерпретатора не відповідає `requires-python`; змініть діапазон у `pyproject.toml` або виберіть інший Python |
| Потрібно перестворити середовище | `poetry env remove --all`, далі `poetry env use ...` та `poetry install` |
| Видалити середовище повністю | Виконайте `deactivate`, потім `rmdir /s /q E:\statistic_stata\.venv` |

---

## Короткий підсумок команд

```bat
cd /d E:\statistic_stata
poetry config virtualenvs.in-project true --local
:: скопіювати pyproject.toml (package-mode = false)
poetry env use python
poetry install
poetry env info --path
.venv\Scripts\activate.bat
```
