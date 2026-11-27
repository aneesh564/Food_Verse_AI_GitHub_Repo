from app.services.ai_service import ask_image

SYSTEM = ("You are Food Verse AI, a cautious food-information assistant. "
          "Never claim certainty from an image. Return concise, structured plain text. "
          "State that nutrition is an estimate and mention uncertainty.")
def analyze_food(data: bytes, mime: str) -> dict:
    result = ask_image(
        SYSTEM,
        "Identify the visible food. Give: likely food, visible ingredients, approximate "
        "portion assumptions, estimated calories and macros if reasonably inferable, "
        "confidence, and limitations. Do not invent exact values.",
        data, mime
    )
    if result:
        return {"mode": "AI-assisted", "result": result}
    return {
        "mode": "Demo",
        "result": "Demo analysis: an image was received successfully. Configure OPENAI_API_KEY "
                  "to enable visual food identification. Nutrition cannot be reliably estimated "
                  "until the food and portion size are identified."
    }
