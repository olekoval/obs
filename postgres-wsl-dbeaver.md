# Підключення до PostgreSQL у WSL з DBeaver

## Щоразу перед роботою

1. Відкрийте термінал **Ubuntu (WSL)** і не закривайте його під час роботи.
2. Запустіть PostgreSQL (якщо вже запущений, команда не зашкодить):
   ```bash
   sudo service postgresql start
   ```
3. Перевірте, що статус `online`, а порт `5432`:
   ```bash
   pg_lsclusters
   ```
4. Відкрийте **DBeaver**.
5. У списку зліва двічі клацніть по підключенню до `lateral_study`.
6. Натисніть `F3`, щоб відкрити SQL Editor.

## Параметри підключення (якщо треба створити заново)

**Database → New Database Connection → PostgreSQL**

| Поле     | Значення        |
|----------|-----------------|
| Host     | `localhost`     |
| Port     | `5432`          |
| Database | `lateral_study` |
| Username | `postgres`      |
| Password | ваш пароль (не зберігайте його в цьому файлі) |

## Корисні клавіші DBeaver

- `Ctrl+Enter`: виконати поточний запит
- `Alt+X`: виконати весь скрипт

## Якщо щось не працює

### Connection refused
Сервер не запущений: повторіть кроки 1–3. Якщо статус `online`, дізнайтеся IP командою `hostname -I` і вкажіть першу адресу в полі Host. Для цього сервер має приймати зовнішні з'єднання (`listen_addresses` у `postgresql.conf` та правило в `pg_hba.conf`).

### invalid value for parameter "TimeZone": "Europe/Kiev"
```bash
sudo apt update
sudo apt install tzdata-legacy
sudo service postgresql restart
```

### Забули пароль
```bash
sudo -u postgres psql
```
```
\password postgres
\q
```

## Робота без DBeaver

```bash
sudo -u postgres psql -d lateral_study
```
`\dt` показує таблиці, `\q` виходить із psql.
