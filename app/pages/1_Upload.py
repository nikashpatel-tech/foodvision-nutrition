import streamlit as st
from PIL import Image
from core.nutrition.fdc_client import search_foods, food_details

st.header("1) Upload photo + nutrition lookup (starter)")

uploaded = st.file_uploader("Upload a food photo", type=["jpg", "jpeg", "png"])
if not uploaded:
    st.info("Upload an image to begin.")
    st.stop()

img = Image.open(uploaded).convert("RGB")
st.image(img, caption="Uploaded image", use_container_width=True)

st.subheader("Starter mode (manual label)")
query = st.text_input("Enter the food name (e.g., 'cheeseburger', 'salad')", value="cheeseburger")

if st.button("Search USDA"):
    data = search_foods(query, page_size=5)
    foods = data.get("foods", [])
    if not foods:
        st.error("No matches found.")
        st.stop()

    idx = st.selectbox(
        "Select the best USDA match",
        options=list(range(len(foods))),
        format_func=lambda i: f"{foods[i]['description']} (FDC {foods[i]['fdcId']})"
    )

    fdc_id = foods[idx]["fdcId"]
    details = food_details(fdc_id)

    st.subheader("Nutrients (as provided by USDA entry)")
    nutrients = details.get("foodNutrients", [])
    shown = 0
    for n in nutrients:
        if "amount" in n and "nutrient" in n:
            name = n["nutrient"].get("name", "Unknown")
            unit = n["nutrient"].get("unitName", "")
            st.write(f"- {name}: {n['amount']} {unit}")
            shown += 1
        if shown >= 25:
            break 