from app.services.ai_service import ask_text

def generate_recipe(payload) -> dict:
    prompt = (
        f"Create one practical recipe using these ingredients: {payload.ingredients}. "
        f"Cuisine: {payload.cuisine}. Dietary preferences: {payload.dietary_preferences}. "
        f"Time limit: {payload.time_minutes} minutes. Servings: {payload.servings}. "
        "Return title, short description, ingredients with quantities, numbered steps, "
        "prep/cook time, and substitutions. Flag common allergens where relevant. "
        "Do not assume an ingredient is available if not listed; pantry basics may be labelled."
    )
    result = ask_text("You are a practical cooking assistant. Be clear and food-safe.", prompt)
    if result:
        return {"mode": "AI-assisted", "result": result}
    return {"mode": "Demo", "result":
        f"Demo recipe for {payload.servings}: prepare a simple {payload.cuisine} dish with "
        f"{payload.ingredients}. Organize ingredients, cook thoroughly, season to taste, "
        f"and verify that all ingredients meet the stated preference ({payload.dietary_preferences}). "
        "Configure OPENAI_API_KEY for a complete generated recipe with quantities and steps."}
