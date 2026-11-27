from pydantic import BaseModel, Field

class RecipeRequest(BaseModel):
    ingredients: str = Field(min_length=2, max_length=1200)
    cuisine: str = "Any"
    dietary_preferences: str = "None"
    time_minutes: int = Field(default=30, ge=5, le=240)
    servings: int = Field(default=2, ge=1, le=12)

class NutritionRequest(BaseModel):
    age: int = Field(ge=13, le=100)
    goal: str = "Balanced eating"
    activity: str = "Moderate"
    dietary_preferences: str = "None"
    allergies: str = "None"
    meals_per_day: int = Field(default=3, ge=2, le=6)
