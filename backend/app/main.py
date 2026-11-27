from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.config import MAX_UPLOAD_MB
from app.schemas import RecipeRequest, NutritionRequest
from app.services.ai_service import ai_enabled
from app.services.food_service import analyze_food
from app.services.freshness_service import analyze_freshness
from app.services.hygiene_service import analyze_hygiene
from app.services.recipe_service import generate_recipe
from app.services.nutrition_service import generate_plan

app = FastAPI(title="Food Verse AI API", version="1.0.0",
              description="Multimodal food intelligence prototype API.")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True, allow_methods=["*"], allow_headers=["*"]
)

async def read_upload(file: UploadFile, allowed: set[str]) -> tuple[bytes, str]:
    if file.content_type not in allowed:
        raise HTTPException(415, f"Unsupported file type: {file.content_type}")
    data = await file.read()
    if not data:
        raise HTTPException(400, "Uploaded file is empty.")
    if len(data) > MAX_UPLOAD_MB * 1024 * 1024:
        raise HTTPException(413, f"File exceeds {MAX_UPLOAD_MB} MB limit.")
    return data, file.content_type

@app.get("/api/health")
def health():
    return {"status": "ok", "ai_enabled": ai_enabled(), "service": "Food Verse AI"}

@app.post("/api/food/analyze")
async def food_analyze(file: UploadFile = File(...)):
    data, mime = await read_upload(file, {"image/jpeg", "image/png", "image/webp"})
    try:
        return analyze_food(data, mime)
    except Exception as exc:
        raise HTTPException(502, f"Food analysis failed: {str(exc)}")

@app.post("/api/freshness/analyze")
async def freshness_analyze(file: UploadFile = File(...)):
    data, mime = await read_upload(file, {"image/jpeg", "image/png", "image/webp"})
    try:
        return analyze_freshness(data, mime)
    except Exception as exc:
        raise HTTPException(502, f"Freshness screening failed: {str(exc)}")

@app.post("/api/hygiene/analyze")
async def hygiene_analyze(file: UploadFile = File(...)):
    data, _ = await read_upload(file, {"video/mp4", "video/webm", "video/quicktime"})
    try:
        return analyze_hygiene(data)
    except ValueError as exc:
        raise HTTPException(400, str(exc))
    except Exception as exc:
        raise HTTPException(502, f"Hygiene analysis failed: {str(exc)}")

@app.post("/api/recipes/generate")
def recipe_generate(payload: RecipeRequest):
    try:
        return generate_recipe(payload)
    except Exception as exc:
        raise HTTPException(502, f"Recipe generation failed: {str(exc)}")

@app.post("/api/nutrition/plan")
def nutrition_plan(payload: NutritionRequest):
    try:
        return generate_plan(payload)
    except Exception as exc:
        raise HTTPException(502, f"Nutrition planning failed: {str(exc)}")
