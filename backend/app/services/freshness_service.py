from app.services.ai_service import ask_image

SYSTEM = ("You are a cautious food visual-screening assistant. A photo cannot establish "
          "microbial safety or prove freshness. Never tell users that food is safe to eat.")
def analyze_freshness(data: bytes, mime: str) -> dict:
    result = ask_image(
        SYSTEM,
        "Describe visible appearance only. Note possible visible warning signs such as "
        "mould-like growth, unusual discoloration, wilting, bruising, or texture changes. "
        "Give a cautious visual screening category (no obvious visual concern / visible "
        "concern / unclear), explain uncertainty, and advise checking smell, storage time, "
        "temperature and expiry. Do not make a safe-to-eat determination.",
        data, mime
    )
    if result:
        return {"mode": "AI-assisted", "result": result}
    return {
        "mode": "Demo",
        "result": "Demo screening: upload received. Configure OPENAI_API_KEY for visual "
                  "screening. A photo alone cannot determine freshness or food safety. "
                  "Check storage history, temperature, smell, expiry and any visible mould."
    }
