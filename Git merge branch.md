[[Git_merge_pdf.pdf]]
# Повний цикл роботи з гілкою Git (створення, злиття, видалення)

### 1. Створення гілки та публікація на GitHub
```bash
# Створити нову гілку та перейти на неї
git switch -c historgram
# Зберегти зміни у гілці
git add .
git commit -m "Опис змін"
# Відправити нову гілку на GitHub та зв'язати її з локальною
git push -u origin historgram
### 2. Злиття гілки в основну (`main`)
# Перейти на основну гілку
git switch main
# Отримати останні зміни з віддаленого репозиторію
git pull origin main
# Влити зміни з гілки historgram у main
git merge historgram
# Відправити оновлену гілку main на GitHub
git push origin main
### 3. Видалення непотрібної гілки (локально та на GitHub)
# Видалити гілку на локальному комп'ютері (безпечно, якщо вона вже злита)
git branch -d historgram
# Примусове видалення локальної гілки (якщо зміни не злиті та не потрібні)
git branch -D historgram
# Видалити гілку на GitHub
git push origin --delete historgram
# Очистити локальні посилання на видалені віддалені гілки та перевірити список гілок
git fetch -p
git branch -a
```