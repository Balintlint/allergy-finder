import os
from dotenv import load_dotenv
from google import genai
from PIL import Image
import streamlit as st

# Load environment variables from local .env file
load_dotenv()

st.set_page_config(
    page_title="Allergy Finder",
    page_icon="🔍",
    layout="centered",
)

# Sidebar for API key configuration
with st.sidebar:
    st.header("⚙️ Settings")
    env_api_key = os.getenv("GEMINI_API_KEY", "")
    if env_api_key:
        st.success("API key loaded from .env file.")
        api_key = env_api_key
    else:
        api_key = st.text_input(
            "Gemini API Key",
            type="password",
            help="Get a free API key from Google AI Studio (aistudio.google.com).",
        )
    st.markdown("---")
    st.markdown(
        "**How it works:**\n"
        "1. Select the allergens you want to avoid.\n"
        "2. Upload a photo of a foreign food label/menu or paste text.\n"
        "3. Get a clear breakdown separating **confirmed allergens** from **may contain** warnings."
    )

# Main UI
st.title("🔍 Allergy Finder")
st.caption(
    "AI-powered foreign menu and food label scanner that separates confirmed allergens "
    "from 'may contain' cross-contamination risks."
)

DEFAULT_ALLERGENS = [
    "Gluten (Wheat, Barley, Rye, Oats)",
    "Milk / Lactose",
    "Peanuts",
    "Tree Nuts",
    "Soy",
    "Eggs",
    "Fish",
    "Crustaceans / Shellfish",
    "Sesame",
    "Celery",
    "Mustard",
]

selected_allergens = st.multiselect(
    "1. Select allergens to check for:",
    options=DEFAULT_ALLERGENS,
    default=["Gluten (Wheat, Barley, Rye, Oats)", "Milk / Lactose"],
)

custom_allergens = st.text_input(
    "Optional: Add other ingredients or allergens (comma-separated):",
    placeholder="e.g., lupin, sulfites, buckwheat",
)

uploaded_file = st.file_uploader(
    "2. Upload a photo of a foreign food label or menu (JPG, PNG, WEBP):",
    type=["jpg", "jpeg", "png", "webp"],
)

image = None
if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded label / menu")

text_input = st.text_area(
    "3. And/or paste foreign ingredient text or menu items:",
    height=130,
    placeholder="Paste ingredients or dish descriptions in any language...",
)

if st.button("Analyze Allergens", type="primary"):
    all_allergens = list(selected_allergens)
    if custom_allergens.strip():
        extras = [item.strip() for item in custom_allergens.split(",") if item.strip()]
        all_allergens.extend(extras)

    if not api_key:
        st.error("Missing Gemini API key. Add it to your .env file or paste it in the sidebar.")
    elif not all_allergens:
        st.warning("Please select or enter at least one allergen to check.")
    elif image is None and not text_input.strip():
        st.warning("Please upload an image or paste text to analyze.")
    else:
        allergen_list_str = ", ".join(all_allergens)
        prompt = f"""
You are a strict, safety-focused food allergen and ingredient analyst helping travelers read foreign food labels and restaurant menus.

Target allergens to check for: {allergen_list_str}

Analyze the provided image and/or text carefully (first transcribing and translating any foreign-language text into English).
You MUST structure your response using the exact five Markdown sections below, keeping CONFIRMED allergens and MAY CONTAIN / TRACE risks strictly separate:

### 🚨 Confirmed Allergens (Definite)
- List ONLY the target allergens (or hidden derivatives, e.g., wheat/barley/malt/soy sauce for gluten, whey/casein for milk) that are explicitly present in the ingredient list or inherently part of the dish.
- Briefly explain which exact foreign word/ingredient triggered each match.
- If none of the target allergens are definitely present, write: **None detected in main ingredients.**

### ⚠️ May Contain / Cross-Contamination Risks
- List ONLY the target allergens mentioned in precautionary statements (e.g., "may contain", "traces of", "produced in a facility that handles...") OR high-probability restaurant cross-contamination risks (e.g., shared fryers, shared cooking surfaces).
- Clearly distinguish between explicit label warnings and inferred preparation risks.
- If none apply, write: **No 'may contain' warnings or cross-contamination risks detected.**

### ✅ Appears Safe (Selected Allergens Not Detected)
- List the target allergens from the user's selection that were NOT found in either category above.

### 📝 Ingredient & Dish Translation
- Provide a clear English translation of the ingredients or menu items shown in the input.

### 🗣️ Allergy Alert Card (Original Language)
- Write a short, polite 2–3 sentence message in the **detected original language** of the label/menu that the user can show to restaurant staff or shop assistants stating they cannot eat the confirmed/selected allergens.
"""

        contents = [prompt]
        if text_input.strip():
            contents.append(f"Text provided by user:\n{text_input.strip()}")
        if image is not None:
            contents.append(image)

        try:
            client = genai.Client(api_key=api_key)
            with st.spinner("Analyzing ingredients and allergens with Gemini AI..."):
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=contents,
                )
            st.markdown("---")
            st.markdown(response.text)
        except Exception as exc:
            st.error(f"Analysis failed: {exc}")

st.markdown("---")
st.caption(
    "Disclaimer: AI-generated results are for informational support only. "
    "Always verify severe food allergies directly with the manufacturer or restaurant staff."
)
