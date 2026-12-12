from langchain_core.tools import tool


@tool
def calculate_tdee_and_macros(age: int, gender: str, weight_lbs: float, height_in: float, activity_level: str, fitness_goal: str) -> str:
    """Calculate TDEE and daily calorie, protein, carbohydrate, and fat targets from physical stats and a fitness goal."""
    print("The agent is using calculate_tdee_and_macros tool")
    weight_kg = weight_lbs / 2.20462
    height_cm = height_in * 2.54
    if gender.lower() in ("male", "man", "m"):
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age + 5
    else:
        bmr = 10 * weight_kg + 6.25 * height_cm - 5 * age - 161
    multipliers = {"sedentary": 1.2, "lightly active": 1.375, "moderately active": 1.55, "very active": 1.725}
    tdee = bmr * multipliers.get(activity_level.lower(), 1.375)
    goal_clean = fitness_goal.lower()
    if "loss" in goal_clean or "cut" in goal_clean:
        target_calories = tdee - 500
    elif "gain" in goal_clean or "bulk" in goal_clean:
        target_calories = tdee + 300
    else:
        target_calories = tdee
    protein_g = weight_lbs
    protein_calories = protein_g * 4
    fat_calories = target_calories * 0.25
    fat_g = fat_calories / 9
    carb_calories = target_calories - protein_calories - fat_calories
    carb_g = max(carb_calories / 4, 50)
    return (
        f"--- Daily Nutritional Profile ---\n"
        f"Maintenance TDEE: {round(tdee)} kcal/day\n"
        f"Target Daily Calories: {round(target_calories)} kcal/day ({fitness_goal.title()})\n"
        f"Protein Target: {round(protein_g)}g ({round(protein_calories)} kcal)\n"
        f"Carbs Target: {round(carb_g)}g ({round(carb_calories)} kcal)\n"
        f"Fats Target: {round(fat_g)}g ({round(fat_calories)} kcal)\n"
    )


@tool
def filter_recipes_by_macros(target_calories: float, target_protein: float, dietary_restrictions: str = "none") -> str:
    """Find meal prep recipes by maximum meal calories, desired protein, and dietary restrictions."""
    print("The agent is using filter_recipes_by_macros tool")
    recipes = [
        {"name": "Grilled Chicken & Quinoa Harvest Bowl", "calories": 550, "protein": 48, "carbs": 52, "fat": 14, "diet": "dairy-free", "ingredients": ["6oz Chicken Breast", "1 cup Quinoa", "1 cup Roasted Broccoli", "1 tbsp Olive Oil"]},
        {"name": "Lean Beef & Sweet Potato Skillet", "calories": 620, "protein": 52, "carbs": 58, "fat": 16, "diet": "gluten-free", "ingredients": ["6oz 93/7 Ground Beef", "1.5 cups Diced Sweet Potato", "1 cup Bell Peppers", "1 tbsp Avocado Oil"]},
        {"name": "Tofu & Black Bean Protein Wrap", "calories": 480, "protein": 35, "carbs": 60, "fat": 12, "diet": "vegetarian", "ingredients": ["6oz Firm Tofu", "1/2 cup Black Beans", "1 High-Protein Tortilla", "1/4 Avocado", "Salsa"]},
        {"name": "Baked Salmon & Asparagus Prep", "calories": 590, "protein": 44, "carbs": 38, "fat": 22, "diet": "pescatarian", "ingredients": ["6oz Salmon Fillet", "1 cup Asparagus", "1 cup Brown Rice", "Lemon Garlic Seasoning"]},
    ]
    diet_clean = dietary_restrictions.strip().lower()
    matching_recipes = [
        r for r in recipes
        if r["calories"] <= target_calories
        and r["protein"] >= target_protein * 0.7
        and (diet_clean == "none" or diet_clean == r["diet"])
    ]
    if not matching_recipes:
        return "No recipes match those calorie, protein, and dietary requirements. Try adjusting your targets."
    output = "--- Recommended Meal Prep Recipes ---\n"
    for r in matching_recipes:
        output += f"\n- {r['name']} ({r['diet'].title()})\n"
        output += f" Macros: {r['calories']} kcal | {r['protein']}g Protein | {r['carbs']}g Carbs | {r['fat']}g Fat\n"
        output += f" Ingredients: {', '.join(r['ingredients'])}\n"
    return output


@tool
def generate_shopping_list_csv(weekly_meal_plan: str) -> str:
    """Return a starter grocery shopping list as CSV text for a weekly meal plan."""
    print("The agent is using generate_shopping_list_csv tool")
    csv_header = "Category,Item,Quantity,Notes\n"
    csv_rows = [
        "Proteins,Chicken Breast,2.5 lbs,Raw / Boneless Skinless",
        "Proteins,93/7 Ground Beef,2.0 lbs,Lean Ground Beef",
        "Proteins,Salmon Fillets,1.5 lbs,Fresh Wild Caught",
        "Carbohydrates,Quinoa,1 Bag (16oz),Dry",
        "Carbohydrates,Sweet Potatoes,4 Large,Produce",
        "Carbohydrates,Brown Rice,1 Bag (32oz),Dry",
        "Vegetables,Fresh Broccoli,2 Crowns,Produce",
        "Vegetables,Asparagus,1 Bunch,Produce",
        "Vegetables,Bell Peppers,3 Mixed,Produce",
        "Healthy Fats,Olive Oil,1 Bottle,Pantry",
        "Healthy Fats,Avocados,3 Medium,Produce",
    ]
    csv_content = csv_header + "\n".join(csv_rows)
    return f"GROCERY_LIST_CSV_START\n{csv_content}\nGROCERY_LIST_CSV_END"
