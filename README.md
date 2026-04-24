````md
# AI Powered Bible & Quran API

Backend API for an intelligent religious question-answering system built with **Django + Django REST Framework + Machine Learning**.

This project uses **uv** as the Python package manager for fast dependency installation and environment management.

---

# 🚀 Tech Stack

- Python
- uv
- Django
- Django REST Framework
- scikit-learn
- SQLite / PostgreSQL
- Joblib

---

# 📁 Project Structure

```text
project_root/
│── api/
│── services/
│── ml/
│   ├── topic_model.pkl
│   └── source_model.pkl
│── manage.py
│── pyproject.toml
│── uv.lock
````

---

# ⚙️ Setup Instructions (Using uv)

## 1. Clone Project

```bash
git clone <repo-url>
cd project_name
```

---

## 2. Install uv

If not installed:

```bash
pip install uv
```

---

## 3. Create Virtual Environment

```bash
uv venv
```

Activate:

### Windows

```bash
.venv\Scripts\activate
```

### Mac/Linux

```bash
source .venv/bin/activate
```

---

## 4. Install Dependencies

```bash
uv sync
```

or

```bash
uv pip install -r requirements.txt
```

---

## 5. Run Migrations

```bash
uv run python manage.py migrate
```

---

## 6. Start Development Server

```bash
uv run python manage.py runserver
```

Server runs at:

```text
http://127.0.0.1:8000/
```

---

# 🔥 Main API Endpoint

## Ask AI

```http
POST /api/ask-ai/
```

---

# 📥 Request Body

```json
{
  "question": "What does the Bible say about love?"
}
```

---

# 📤 Example Response

```json
{
  "question": "What does the Bible say about love?",
  "predicted_topic": "love",
  "predicted_source": "bible",
  "total_results": 1,
  "verses": [
    {
      "book": "1 Corinthians",
      "chapter": 13,
      "verse": 4,
      "text": "Love is patient, love is kind.",
      "source": "bible",
      "topic": "love"
    }
  ]
}
```

---

# 📱 Frontend Integration

Use any frontend framework:

* React
* React Native
* Flutter
* Vue.js
* Android Java/Kotlin
* iOS Swift

---

# 📌 JavaScript Example

```javascript
fetch("http://127.0.0.1:8000/api/ask-ai/", {
  method: "POST",
  headers: {
    "Content-Type": "application/json"
  },
  body: JSON.stringify({
    question: "What does Quran say about prayer?"
  })
})
.then(res => res.json())
.then(data => console.log(data));
```

---

# 🧠 AI Models

Two saved ML models:

* `ml/topic_model.pkl`
* `ml/source_model.pkl`

Loaded by backend automatically.

---

# 🛠 Useful uv Commands

## Add Package

```bash
uv add django
uv add djangorestframework
uv add scikit-learn
```

---

## Remove Package

```bash
uv remove package-name
```

---

## Run Python Script

```bash
uv run python script.py
```

---

## Freeze Dependencies

```bash
uv lock
```

---

# 🌍 Production Deployment

Can deploy to:

* Render
* Railway
* Heroku

---

# 🔐 CORS (If Frontend Runs Separately)

Install:

```bash
uv add django-cors-headers
```

Then add to Django settings:

```python
INSTALLED_APPS = [
    ...
    "corsheaders",
]

MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    ...
]

CORS_ALLOW_ALL_ORIGINS = True
```

---

# 📌 Important Fields Returned

| Field            | Meaning                   |
| ---------------- | ------------------------- |
| question         | Original user question    |
| predicted_topic  | AI detected topic         |
| predicted_source | bible / quran / both      |
| total_results    | Number of verses returned |
| verses           | List of matching verses   |

---

# 👨‍💻 Developer Notes

Frontend should:

* Handle loading state
* Handle empty results
* Display verse cards nicely
* Support dark mode
* Add speech input later

---

# ✅ Ready For Frontend Team

Run backend:

```bash
uv run python manage.py runserver
```

Then frontend uses:

```text
POST /api/ask-ai/
```

with:

```json
{
  "question": "user question"
}
```

And render response.

```
```
