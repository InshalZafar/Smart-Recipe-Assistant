import streamlit as st
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage
from typing import TypedDict, List, Optional

# ---- Define State ----
class RecipeState(TypedDict):
    cuisine: str
    meal_type: str
    food_type: str
    constraints: str
    ingredients: List[str]
    attempts: int
    recipe: Optional[str]
    feedback: Optional[str]
    nutrition: Optional[str]
    age_suitability: Optional[str]
    pros_cons: Optional[str]
    missing: Optional[List[str]]
    alternatives: Optional[str]
    suggested_recipes: List[str]

# ---- Ingredients Pool ----
ALL_INGREDIENTS = [
    "chickpeas", "tomatoes", "onions", "garlic", "bell pepper", "spinach",
    "potatoes", "carrots", "coconut milk", "mushrooms", "lentils", "green peas",
    "chicken", "beef", "mutton", "salmon", "fish", "egg"
]

# ---- Substitutions Map ----
SUBSTITUTES = {
    "coconut milk": ["cashew cream", "almond milk"],
    "chicken": ["tofu", "mushroom"],
    "egg": ["chia egg", "tofu"],
    "mutton": ["beef", "mushroom"],
    "spinach": ["kale", "cabbage"]
}

# ---- Streamlit UI ----
st.set_page_config(page_title="Smart Recipe Assistant", page_icon="🧑‍🍳")
st.title("🧠 Smart Recipe Assistant (LangGraph Enhanced)")

api_key = st.text_input("🔑 OpenAI API Key", type="password")

meal_type = st.selectbox("🍽️ Select Meal Type", ["Dinner", "Lunch", "Breakfast", "Snack"])
cuisine = st.selectbox("🌍 Select Cuisine", ["Indian", "Italian", "Mexican", "Thai", "Middle Eastern", "Pakistani", "Chinese"])
food_type = st.selectbox("🥩 Select Food Type", ["Non-Vegetarian", "Vegetarian", "Vegan", "All"])
constraints = st.multiselect("🚫 Additional Dietary Constraints", ["None", "gluten-free", "keto", "nut-free", "low-carb", "dairy-free"])

st.markdown("🧄 **Select Available Ingredients:**")
selected_ingredients = []
cols = st.columns(3)
for i, ing in enumerate(ALL_INGREDIENTS):
    if cols[i % 3].checkbox(ing):
        selected_ingredients.append(ing)

# Extra ingredients
add_other = st.checkbox("➕ Add Other Ingredients")
if add_other:
    other_input = st.text_input("Enter other ingredients (comma-separated):")
    if other_input:
        other_ingredients = [i.strip() for i in other_input.split(",") if i.strip()]
        selected_ingredients.extend(other_ingredients)

submit = st.button("Generate Recipe")

# ---- LangGraph Nodes ----
def get_input(state: RecipeState) -> RecipeState:
    return state

def suggest_recipe(state: RecipeState) -> RecipeState:
    prompt = f"""
    Create a {state['meal_type']} recipe with a {state['cuisine']} theme.
    Food Type: {state['food_type']}
    Constraints: {state['constraints']}
    Ingredients: {state['ingredients']}
    Include detailed cooking steps.
    """
    response = llm.invoke([HumanMessage(content=prompt)])
    recipe = response.content
    return {
        **state,
        "recipe": recipe,
        "suggested_recipes": state.get("suggested_recipes", []) + [recipe]
    }

def analyze_recipe(state: RecipeState) -> RecipeState:
    prompt = f"""
    Analyze the following recipe:
    {state['recipe']}

    Return in the following format:
    Nutrition:
    <calories, protein, carbs, fats>

    Age suitability:
    <who this meal is good or bad for and why>

    Pros and cons:
    <bullet points of benefits and drawbacks>
    """
    response = llm.invoke([HumanMessage(content=prompt)])
    content = response.content

    try:
        nutrition = content.split("Nutrition:")[1].split("Age suitability:")[0].strip()
    except IndexError:
        nutrition = "⚠️ Unable to extract nutrition info."
    try:
        age = content.split("Age suitability:")[1].split("Pros and cons:")[0].strip()
    except IndexError:
        age = "⚠️ Age suitability info missing."
    try:
        pros_cons = content.split("Pros and cons:")[1].strip()
    except IndexError:
        pros_cons = "⚠️ Pros and cons section not found."

    return {
        **state,
        "nutrition": nutrition,
        "age_suitability": age,
        "pros_cons": pros_cons
    }

def ingredient_check(state: RecipeState) -> RecipeState:
    st.subheader("🧠 Suggested Recipe")
    st.write(state["recipe"])

    st.markdown("### 🧪 Nutritional Info")
    st.info(state["nutrition"])
    st.markdown("### 👤 Age Suitability")
    st.warning(state["age_suitability"])
    st.markdown("### ✅ Pros & ❌ Cons")
    st.write(state["pros_cons"])

    # proceed = st.radio("❓ Do you have all the ingredients for this recipe?", ["Yes", "No"], key=state["attempts"] + 100)
    # if proceed == "No":
    #     missing_input = st.text_input("Please list missing ingredients (comma-separated):", key=state["attempts"] + 200)
    #     if missing_input:
    #         missing = [x.strip().lower() for x in missing_input.split(",") if x.strip()]
    #         alt_text = ""
    #         for ing in missing:
    #             if ing in SUBSTITUTES:
    #                 alt_text += f"🔄 *{ing}* → {', '.join(SUBSTITUTES[ing])}\n"
    #             else:
    #                 alt_text += f"❌ No substitute found for *{ing}*\n"
    #         st.markdown("### 🔁 Suggested Substitutes")
    #         st.info(alt_text)
    #         return {**state, "missing": missing, "alternatives": alt_text}
    # return state

def get_feedback(state: RecipeState) -> RecipeState:
    feedback = st.radio("Do you like this recipe?", ["Yes", "No"], key=state["attempts"])
    return {**state, "feedback": feedback}

def decide_next_step(state: RecipeState) -> str:
    if state["feedback"] == "Yes" or state["attempts"] >= 3:
        return "End"
    else:
        return "SuggestRecipe"

def end_node(state: RecipeState) -> RecipeState:
    st.success("🧾 Session complete.")
    last_two = state["suggested_recipes"][-2:]  # Get the last 2 recipes

    if last_two:
        st.markdown("### 🍲 Last Two Suggested Recipes")
        for i, r in enumerate(last_two, 1):
            with st.expander(f"📄 Recipe {i}"):
                st.write(r)
    return state


# ---- LangGraph Setup ----
if submit and api_key and selected_ingredients:
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7, openai_api_key=api_key)

    builder = StateGraph(RecipeState)
    builder.add_node("GetInput", get_input)
    builder.add_node("SuggestRecipe", suggest_recipe)
    builder.add_node("AnalyzeRecipe", analyze_recipe)
    builder.add_node("IngredientCheck", ingredient_check)
    builder.add_node("GetFeedback", get_feedback)
    builder.add_node("End", end_node)

    builder.set_entry_point("GetInput")
    builder.add_edge("GetInput", "SuggestRecipe")
    builder.add_edge("SuggestRecipe", "AnalyzeRecipe")
    builder.add_edge("AnalyzeRecipe", "IngredientCheck")
    builder.add_edge("IngredientCheck", "GetFeedback")
    builder.add_conditional_edges("GetFeedback", decide_next_step, {
        "SuggestRecipe": "SuggestRecipe",
        "End": "End"
    })

    builder.add_edge("End", END)
    graph = builder.compile()

    state = {
        "meal_type": meal_type,
        "cuisine": cuisine,
        "food_type": food_type,
        "constraints": ", ".join(constraints),
        "ingredients": selected_ingredients,
        "attempts": 0,
        "recipe": None,
        "feedback": None,
        "nutrition": None,
        "age_suitability": None,
        "pros_cons": None,
        "missing": [],
        "alternatives": None,
        "suggested_recipes": []
    }

    for i in range(3):
        state["attempts"] = i + 1
        result = graph.invoke(state)
        if result["feedback"] == "Yes":
            break
