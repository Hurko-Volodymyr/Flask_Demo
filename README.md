# Flask Chat Cache Demo

Демо-проєкт для показу:
- імітації обміну повідомленнями в чаті;
- кешування відповідей на бекенді Flask;
- деплою на Render.

## Що демонструється

1. Користувач надсилає повідомлення.
2. Flask API `/api/chat` шукає відповідь у кеші (`Flask-Caching`).
3. Якщо запису немає, бот імітує "важку" обробку (`sleep(2)`), повертає відповідь і кладе її в кеш.
4. Якщо те саме повідомлення надіслати повторно, відповідь прийде значно швидше та з прапорцем `cached: true`.

## Локальний запуск

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Після запуску відкрий: `http://127.0.0.1:5000`

## Підготовка репозиторію

```bash
git init
git add .
git commit -m "Add Flask chat cache demo project"
```

## Деплой на Render (через GitHub)

1. Створи новий репозиторій на GitHub.
2. Запуш локально:

```bash
git branch -M main
git remote add origin <YOUR_GITHUB_REPO_URL>
git push -u origin main
```

3. У Render:
   - `New +` -> `Blueprint`
   - обери свій GitHub-репозиторій;
   - Render підхопить `render.yaml` автоматично.

Після деплою отримаєш URL виду:
`https://flask-chat-cache-demo.onrender.com`
