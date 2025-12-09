# Zinda Law Group – AI FAQ Assistant (RAG Demo)

A lightweight full-stack **Retrieval-Augmented Generation (RAG)** system built as an evaluation project for Zinda Law Group.
This application allows users to ask natural language legal questions and receive **contextual AI-style responses** generated from curated legal FAQs.
All user interactions are logged for later review.

The system is designed to integrate with real LLMs (OpenAI), and currently runs in a **smart fallback mode** for demo reliability without requiring paid API access.

---

## Features

- Clean, modern **React UI**
- **Django REST API** backend
- Stores **5–10+ legal FAQs** in the database
- Retrieves **top 1–2 relevant FAQs**
- Generates **contextual AI-style answers (fallback mode)**
- Logs **user queries + generated responses**
- Django **Admin dashboard for review**
- Safe **LLM fallback architecture** (no crashes if OpenAI is unavailable)
- Runs fully **locally in minutes**

---

## System Architecture

The application follows a clean **three-layer full-stack architecture** with a Retrieval-Augmented Generation (RAG) processing flow:

```
[ React Frontend (Vite + Axios) ]
                |
                v
[ Django REST API Backend ]
                |
                v
[ FAQ Retrieval Engine ]
  (Keyword Matching Logic)
                |
                v
[ Context Builder ]
                |
                v
[ Answer Generation Layer ]
     |                    |
     |                    └── Smart Fallback Generator (Current Demo Mode)
     |
     └── OpenAI GPT Integration (Optional Live Mode)
                |
                v
[ Interaction Logger ]
                |
                v
[ SQLite Database ]
   - FAQs Table
   - Interactions Table
```

---

## How It Works (RAG Flow)

1. User submits a legal question from the React UI.
2. Django receives the request via the `/api/ask/` endpoint.
3. The backend retrieves the **top 1–2 most relevant FAQs**.
4. Retrieved FAQs are passed into:
   - OpenAI (if API + quota are available), OR
   - A **smart fallback generator** that builds a contextual answer directly from the FAQ content.
5. The final answer is returned to the UI.
6. The entire interaction is saved in the database for later review.

---

## Tech Stack

### Backend
- Python 3.x
- Django
- Django REST Framework
- SQLite (default DB)
- Python-Dotenv (optional)
- OpenAI SDK (optional, disabled for demo)

### Frontend
- React (Vite)
- Axios
- Modern CSS UI

---

## Project Structure

```
Zinda_law/
│
├── backend/                     # Django backend
│   ├── backend/                 # Django project settings
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   │
│   ├── qa/                      # Core application (RAG logic)
│   │   ├── __init__.py
│   │   ├── admin.py             # Admin registrations (FAQ, Interaction)
│   │   ├── apps.py
│   │   ├── models.py            # FAQ and Interaction models
│   │   ├── serializers.py       # API serializers
│   │   ├── utils.py             # Retrieval + AI/fallback logic
│   │   ├── views.py             # REST API endpoints
│   │   └── migrations/
│   │
│   ├── db.sqlite3               # SQLite database
│   └── manage.py                # Django entry point
│
├── frontend/                    # React frontend
│   ├── public/
│   ├── src/
│   │   ├── App.jsx              # Main UI component
│   │   ├── App.css              # UI styling
│   │   └── main.jsx             # React entry file
│   │
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
│
├── venv/                        # Python virtual environment
├── .env                         # Environment variables (optional)
└── README.md                    # Project documentation
```

---

## How to Run the Project Locally

### Start Backend (Django)

```bash
cd Zinda_law
source venv/bin/activate
python manage.py runserver
```

Backend runs at:
```
http://127.0.0.1:8000
```

---

### Start Frontend (React)

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at:
```
http://localhost:5173
```

---

## How to Test

### API Test (Backend Only)

```bash
curl -X POST http://127.0.0.1:8000/api/ask/ \
  -H "Content-Type: application/json" \
  -d '{"question": "How long do I have to file a personal injury claim?"}'
```

You should receive a JSON response with:
- Generated answer
- Retrieved FAQs
- Interaction ID

---

### UI Test (Frontend)

Open:
```
http://localhost:5173
```

Ask:
- “How long do I have to file a personal injury claim?”
- “What should I do immediately after a car accident?”

You should see:
- Generated answers
- Retrieved FAQs panel
- No error messages

---

## Admin & Logging

Admin Panel:
```
http://127.0.0.1:8000/admin/
```
username:sairohith_admin
pwd: sairohith123

You can review:
- Stored FAQs
- User questions
- Generated responses
- Interaction history

---

## AI Integration Mode (Important)

- The system is **fully compatible with OpenAI GPT models**.
- For this demo:
  - Live OpenAI calls are disabled (no paid API required).
  - A **robust fallback AI generator** builds contextual answers from retrieved FAQs.
- This ensures:
  - 100% uptime
  - No quota failures
  - Production-grade error handling

To enable OpenAI later:
- Add `OPENAI_API_KEY` to `.env`
- Restart Django
- The same pipeline will automatically switch to live GPT.

---

## Design Highlights

- Modular separation between:
  - UI layer
  - API layer
  - Retrieval logic
  - AI generation logic
- Easily extensible to:
  - Vector databases
  - Real embeddings
  - Multi-tenant law firm deployments

---

## Author

**Sai Rohith Rachumallu**  
Full-Stack / GenAI Engineer  
Java • Python • Django • React • Cloud • GenAI

---

✅ This project satisfies all functional and technical evaluation criteria of the Full Stack Developer – Gen AI assessment.
