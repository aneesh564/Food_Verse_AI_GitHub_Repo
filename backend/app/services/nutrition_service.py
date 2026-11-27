from app.services.ai_service import ask_text

def generate_plan(payload) -> dict:
    prompt = (
        f"Create a general, non-medical {payload.meals_per_day}-meal example plan. "
        f"Age: {payload.age}; goal: {payload.goal}; activity: {payload.activity}; "
        f"dietary preferences: {payload.dietary_preferences}; allergies: {payload.allergies}. "
        "Give meal ideas, variety, hydration reminder, and practical substitutions. "
        "Do not prescribe calories, diagnose, or promise weight change. Treat allergies as strict "
        "avoidance constraints. Include a note to consult a registered dietitian for medical needs."
    )
    result = ask_text("You provide general nutrition education, not medical advice.", prompt)
    if result:
        return {"mode": "AI-assisted", "result": result}
    return {"mode": "Demo", "result":
        f"Demo plan: build {payload.meals_per_day} balanced meals around vegetables/fruit, "
        "a protein source, whole grains or other high-fibre carbohydrates, and healthy fats. "
        f"Respect preferences ({payload.dietary_preferences}) and avoid listed allergies "
        f"({payload.allergies}). Configure OPENAI_API_KEY for a tailored example plan. "
        "For medical or therapeutic diets, consult a registered dietitian."}
