# Task 10 - Flask Login and Task Manager

## Run locally

```powershell
cd "D:\task 10"
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000/login.

## Render

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`
- Environment variable: `SECRET_KEY=<a strong random value>`
