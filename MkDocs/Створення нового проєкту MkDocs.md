---
tags:
  - mkdocs
---
### Крок 1 Встановіть залежності
```bash
poetry add --group docs mkdocs mkdocs-material
```
### Крок 2 Створіть каркас у корені проєкту
```bash
poetry run mkdocs new .
```
### Крок 3 Налаштуйте `mkdocs.yml`
Замініть його вміст на:
```yaml
site_name: Resume Project Docs

theme:
  name: material

nav:
  - Home: index.md
  - Callbacks: callbacks.md
```
### Крок 4 Створіть файли документації
Вміст `docs/index.md`:
```markdown
# Resume Project

Технічна документація Dash-застосунку.

## Сторінки

| Сторінка | Маршрут | Скрипт |
|----------|---------|--------|
| Packet 21 | `/portfolio/page-packet_21` | `pages/page_packet_21.py` |
```