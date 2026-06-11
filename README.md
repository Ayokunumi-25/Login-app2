# Login Authentication App (Flask + uv)

Modern web-based login/register app with glassmorphism UI.

## Stack
- Python 3.10+ / Flask
- Werkzeug (password hashing)
- Jinja2 templates (all styles embedded — no external CSS files needed)

## Setup with uv

### 1. Install uv (if you haven't)
```bash
pip install uv
```

### 2. Open the project in VS Code, open the terminal (Ctrl + `)

### 3. Create a virtual environment and install dependencies
```bash
uv venv
uv pip install -r requirements.txt
```

### 4. Activate the virtual environment
- Windows:   `.venv\Scripts\activate`
- Mac/Linux: `source .venv/bin/activate`

### 5. Run the app
```bash
python app.py
```

### 6. Open your browser
Visit: http://127.0.0.1:5000

---

## Deploy to Render

1. Push to GitHub
2. New Web Service on render.com → connect repo
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app`
5. Add env variable: `SECRET_KEY` = any long random string
6. Deploy → get your live URL ✓
