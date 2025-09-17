# 📚 Schoology AI Agent (Flask Version)

This is a Flask web app that simulates a Schoology AI bot with assignment tracking.

## 🚀 Features
- Shows assignments as **Overdue (red)**, **Draft Ready (yellow)**, **Submitted (green)**
- Editable drafts with save button
- Submit / Undo submit
- Recycle bin for deleted items (kept 3 days)
- Auto-delete submitted after 12 hours (moves to recycle bin)
- Mobile-first UI (works great on iPad/Safari)
- Cloud-ready (Render/Heroku deployment)

## 🌐 Deploy to Render
1. Fork or upload this repo to your GitHub.
2. Go to [Render](https://render.com).
3. Click **New → Web Service**.
4. Connect this repo.
5. Settings:
   - Environment: `Python 3`
   - Build command:
     ```bash
     pip install -r requirements.txt
     ```
   - Start command:
     ```bash
     gunicorn app:app
     ```
6. Wait for deployment → get your public URL.
7. Open the URL on iPad Safari → Share → *Add to Home Screen* → use as an app.

## ▶️ Local Run (Optional)
```bash
pip install -r requirements.txt
python app.py
```
Then open `http://localhost:5000`.
