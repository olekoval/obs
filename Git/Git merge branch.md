[[Git_merge_pdf.pdf]]

[[git_del_branch.jpeg]]

## ЕТАП 1. СТВОРЕННЯ ГІЛКИ ТА ПУБЛІКАЦІЯ
	  │
	  ├──► 1.1 Переконайтеся, що ви на актуальній main:
	  │         git switch main
	  │         git pull origin main
	  │
	  ├──► 1.2 Створіть нову гілку та перейдіть на неї:
	  │         git switch -c historgram
	  │
	  └──► 1.3 Опублікуйте гілку на GitHub і прив'яжіть tracking-зв'язок:
	            git push -u origin historgram
	  │
	  ▼
## ЕТАП 2. РОБОТА З ГІЛКОЮ
	  │
	  ├──► 2.1 Внесіть зміни у файли та перевірте стан:
	  │         git status
	  │
	  ├──► 2.2 Проіндексуйте та зафіксуйте зміни комітом:
	  │         git add .
	  │         git commit -m "Опис змін"
	  │
	  └──► 2.3 За потреби оновлюйте віддалену гілку під час роботи:
	            git push origin historgram
	            (повторюйте 2.1–2.3, доки задача не буде готова)
	  │
	  ▼
## ЕТАП 3. ЗЛИТТЯ В MAIN
	  │
	  ├──► 3.1 Переконайтеся, що на гілці historgram немає незбережених змін:
	  │         git status
	  │
	  ├──► 3.2 Перейдіть на main та підтягніть останні зміни з remote:
	  │         git switch main
	  │         git pull origin main
	  │
	  ├──► 3.3 Влийте гілку historgram у main:
	  │         git merge historgram
	  │
	  └──► 3.4 Відправте оновлений main на GitHub:
	            git push origin main
	  │
	  ▼
## ЕТАП 4. ВИДАЛЕННЯ НЕПОТРІБНОЇ ГІЛКИ ТА СИНХРОНІЗАЦІЯ
	  │
	  ├──► 4.1 Спочатку видаліть гілку на GitHub (щоб вона не висіла на origin):
	  │         git push origin --delete historgram
	  │         (або через веб-інтерфейс GitHub -> Branches -> іконка кошика)
	  │
	  ├──► 4.2 Видаліть гілку на локальному комп'ютері (перебуваючи на main):
	  │         git branch -d historgram          <-- безпечно після злиття та видалення на origin
	  │         git branch -D historgram          <-- примусово, якщо зміни не злиті й не потрібні
	  │
	  └──► 4.3 Очистіть застарілі remote-посилання та перевірте результат:
	            git fetch -p
	            git branch -a
	            git status

