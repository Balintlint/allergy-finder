# 🔍 Allergy Finder

**Allergy Finder** is an AI-powered web application that helps travelers and people with food allergies safely read foreign-language food labels and restaurant menus. By uploading a photo of an ingredient label/menu or pasting foreign text, users receive an instant English breakdown that **strictly separates confirmed allergens from "may contain" cross-contamination risks**, along with a polite allergy alert card in the local language.

## ✨ Features

- **Multimodal Input (Image + Text):** Upload photos of food packaging or menus (`JPG`, `PNG`, `WEBP`) and/or paste foreign text directly.
- **Confirmed vs. "May Contain" Separation:** Clearly distinguishes between allergens definitely present in the ingredients and precautionary "may contain" / trace warnings.
- **Customizable Allergen Profile:** Choose from major allergens (Gluten, Milk/Lactose, Peanuts, Tree Nuts, Soy, Eggs, Fish, Shellfish, Sesame, Celery, Mustard) or add custom ingredients.
- **Full Ingredient Translation:** Translates foreign ingredient lists and dish descriptions into clear English.
- **Local-Language Staff Card:** Generates a polite 2–3 sentence allergy warning in the detected original language to show restaurant or shop staff.

## 🛠️ Technologies Used

- **Python 3**
- **Streamlit** – Interactive web user interface
- **Google Gemini API (`gemini-3.5-flash-lite`)** via the official `google-genai` SDK – Multimodal OCR, translation, and allergen reasoning
- **Pillow (PIL)** – Image loading and preprocessing
- **python-dotenv** – Secure local environment variable management

## 🚀 Setup & How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Balintlint/allergy-finder.git
   cd allergy-finder
   ```

2. **Install the required packages:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure your free Gemini API key:**
   - Create a free API key in [Google AI Studio](https://aistudio.google.com/).
   - Copy `.env.example` to `.env` and paste your key:
     ```text
     GEMINI_API_KEY=your_actual_api_key
     ```
   - *(Alternatively, you can paste the API key directly into the app's sidebar when running it.)*

4. **Start the application:**
   ```bash
   streamlit run app.py
   ```

## 💡 What I Learned & AI Disclosure

- Built a complete end-to-end multimodal AI prototype combining image input, structured prompt engineering, and a Python web interface.
- Learned how to enforce strict output categorization in LLM prompts so safety-critical distinctions (definite ingredients vs. trace warnings) are never mixed up, as well as how to protect API credentials using `.env` and `.gitignore`.
- **AI Tools Used:** Google Gemini (`gemini-3.5-flash-lite`) powers the core multimodal analysis inside the app, and AI coding assistance (Gemini) was used to structure the Streamlit interface and documentation.
