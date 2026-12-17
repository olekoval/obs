---
tags:
  - mkdocs
---
### 1. Додайте Zensical

bash

```bash
poetry add --group docs zensical
poetry run zensical --help
```

Друга команда перевіряє, що встановлення пройшло успішно.

### 2. Створіть проєкт

У корені `resume/`:

bash

```bash
poetry run zensical new .
```

Команда не перезаписує наявні файли, а якщо `zensical.toml` уже є, поверне помилку. Вона створить таку структуру: [zensical](https://zensical.org/docs/usage/new/index.md)

text

```text
resume/
  zensical.toml                # new
  docs/                        # new
    index.md                   # new, starter page
    markdown.md                # new, starter page
  .github/workflows/docs.yml   # new, GitHub Pages workflow
  app.py
  pages/
  ...
```

`.github/` потрібна лише для публікації через GitHub Actions. Якщо ви не використовуєте GitHub, папку можна видалити.

### 3. Налаштуйте `zensical.toml`

Знайдіть у файлі секцію `[project]` і задайте назву. `site_name` поки що єдине обов'язкове налаштування. [zensical](https://zensical.org/docs/create-your-site/index.md)

toml

```toml
[project]
site_name = "Resume Project Docs"
```

Решту рядків у згенерованому файлі поки не чіпайте.

### 4. Підготуйте сторінки

- Замініть вміст `docs/index.md` на наш вступ (таблиця сторінок із Packet 21), який я давав раніше.
- Створіть `docs/callbacks.md` і вставте опис `update_area`.
- Файл `docs/markdown.md` це приклад синтаксису від Zensical. Залиште його як довідник або видаліть.

Навігацію вручну поки не описуємо: у кроці з `nav` я перевірю точний синтаксис для `zensical.toml`, щоб не вгадувати.

### 5. Запустіть сайт

bash

```bash
poetry run zensical serve
```

Відкрийте `http://127.0.0.1:8000`. Сайт має оновлюватися після збереження файлів. Для статичної збірки є команда `poetry run zensical build`, результат потрапляє в папку `site/`. [ndacyayisenga-droid.github.io](https://ndacyayisenga-droid.github.io/zensical-poc/getting-started/)

### 6. Додайте `site/` у `.gitignore`

text

```text
site/
```