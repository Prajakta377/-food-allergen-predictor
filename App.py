import streamlit as st
import pickle
import pandas as pd

# Load trained model and feature names
model = pickle.load(open("allergen_model.pkl", "rb"))
feature_names = pickle.load(open("feature_names.pkl", "rb"))

st.set_page_config(page_title="Food Allergen Prediction", page_icon="🥗", layout="centered")
st.title("🥗 Food Allergen Prediction Model")
st.markdown("Enter one or more food ingredients (like Sugar, Butter, Salt).")

# User input
ingredient_input = st.text_input("Enter food ingredients (comma separated):", placeholder="e.g., Sugar, Butter, Salt")

if st.button("🔍 Predict"):
    # Create empty row with all features = 0
    input_data = pd.DataFrame([[0]*len(feature_names)], columns=feature_names)

    # Split by commas and normalize
    ingredients = [i.strip().title() for i in ingredient_input.split(",")]

    matches = []
    for ing in ingredients:
        # Find any column that ends with the ingredient name
        for col in feature_names:
            if col.endswith(ing):
                input_data[col] = 1
                matches.append(col)

    if matches:
        prediction = model.predict(input_data)
        if prediction[0] == "Contains":
            st.error(f"⚠️ Prediction: Contains Allergen (matched {matches})")
        else:
            st.success(f"✅ Prediction: Does Not Contain Allergen (matched {matches})")
    else:
        st.warning("No recognized ingredients found. Please try again.")