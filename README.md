# Food Verse AI

A modular, full-stack food intelligence demonstrator built with **React + Vite** and **FastAPI**. It combines image-based food analysis, freshness screening, video-frame hygiene observations, recipe assistance, and personalized nutrition planning.

> **Important:** This is an educational prototype, not a medical, food-safety, or regulatory inspection system. Visual analysis cannot reliably establish microbial contamination, internal spoilage, allergen safety, or restaurant compliance. Treat every result as an estimate and verify with qualified professionals and appropriate testing.

## Features

- **Food recognition:** upload a food image for a best-effort identification and nutrition estimate.
- **Freshness screening:** visual warning-sign checklist and cautious freshness assessment.
- **Hygiene monitoring:** upload a short video; sampled frames are reviewed for visible hygiene practices. This is not a compliance certification.
- **Smart cooking assistant:** generate a recipe from ingredients, cuisine, time, and dietary preferences.
- **Nutrition planner:** create a general meal plan from user-provided goals and dietary preferences.
- **Demo mode:** all modules remain usable without an API key. AI-backed image/video/recipe analysis is enabled when `OPENAI_API_KEY` is configured.

## Architecture

```text
React (Vite)  ──HTTP/JSON + multipart──>  FastAPI
     │                                      │
     └── UI / upload / results              ├── Food analysis service
                                            ├── Freshness screening service
                                            ├── Video frame extraction + review
                                            ├── Recipe generation service
                                            └── Nutrition planning service
                                                   │
                                      OpenAI vision/chat (optional)
```

## Requirements

- Python 3.10+
- Node.js 18+
- npm
- Git
- Optional: OpenAI API key for model-powered analysis

## Run locally

### 1. Backend

```bash
cd backend
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
copy .env.example .env   # Windows
# cp .env.example .env   # macOS/Linux
uvicorn app.main:app --reload
```

Backend: `http://127.0.0.1:8000`  
API docs: `http://127.0.0.1:8000/docs`

Add `OPENAI_API_KEY=...` to `backend/.env` to enable model-backed features. Without it, the app uses clearly labelled demo responses. Never commit `.env`.

### 2. Frontend (new terminal)

```bash
cd frontend
npm install
npm run dev
```

Open the URL printed by Vite (normally `http://localhost:5173`).

The Vite development server proxies `/api` requests to the backend.

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Backend status and AI configuration |
| POST | `/api/food/analyze` | Image-based food identification and estimated nutrition |
| POST | `/api/freshness/analyze` | Visual freshness screening |
| POST | `/api/hygiene/analyze` | Sample and review frames from a video |
| POST | `/api/recipes/generate` | Recipe generation |
| POST | `/api/nutrition/plan` | General meal-plan generation |

Interactive API documentation is available at `/docs`.

## Project structure

```text
food-verse-ai/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── schemas.py
│   │   └── services/
│   │       ├── ai_service.py
│   │       ├── food_service.py
│   │       ├── freshness_service.py
│   │       ├── hygiene_service.py
│   │       ├── recipe_service.py
│   │       └── nutrition_service.py
│   ├── .env.example
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── styles.css
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── .gitignore
└── LICENSE
```

## Notes and limitations

- Nutrition values are approximate and depend on portion size, ingredients, and preparation.
- A photo cannot prove food is safe or fresh. Smell, storage history, temperature, expiry information, and laboratory testing may be necessary.
- Video analysis only reports visible cues in sampled frames. It cannot continuously monitor a kitchen or certify hygiene.
- Do not upload identifiable people or sensitive information without consent.
- The default upload limit is 12 MB; video analysis samples a small number of frames to keep processing manageable.
