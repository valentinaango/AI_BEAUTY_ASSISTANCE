
import streamlit as st
import csv
from pathlib import Path
from urllib.parse import quote_plus

# Find project files
BASE_DIR = Path(__file__).parent
CSV_FILE = BASE_DIR / "tickets.csv"

st.set_page_config(
    page_title="AI Beauty Assistant",
    page_icon="💄"
)

# Load the dataset
def load_dataset():
    with open(CSV_FILE, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows = list(reader)

    required = {"description", "category"}

    if not required.issubset(reader.fieldnames or []):
        raise ValueError("CSV needs description and category columns.")

    for row in rows:
        if not row["description"].strip() or not row["category"].strip():
            raise ValueError("CSV contains empty values.")

    return rows


try:
    dataset = load_dataset()
except Exception as error:
    st.error(f"Dataset problem: {error}")
    st.stop()

# App heading
st.title("💄 AI Beauty Assistant")
st.write(
    "Upload your makeup photo and describe what "
    "you would like help improving."
)

st.success(f"Makeup dataset loaded: {len(dataset)} examples")

# Photo upload
st.subheader("📸 Upload Your Makeup Photo")

photo = st.file_uploader(
    "Choose a photo",
    type=["jpg", "jpeg", "png"]
)

if photo:
    st.image(photo, use_container_width=True)

# Written description
st.subheader("✏️ Describe Your Makeup Concern")

description = st.text_area(
    "What do you need help with?",
    placeholder="Example: My foundation looks cakey."
)

# Makeup suggestions
if st.button("Get Makeup Tips", type="primary"):

    if not description.strip():
        st.warning("Please describe your makeup concern.")

    else:
        words = set(description.lower().split())

        # Find the closest matching dataset example
        best_match = None
        best_score = 0

        for row in dataset:
            example_words = set(
                row["description"].lower().split()
            )

            score = len(words & example_words)

            if score > best_score:
                best_score = score
                best_match = row

        if best_match:
            category = best_match["category"]
        else:
            category = "General"

        st.success("Your makeup suggestions are ready!")

        st.subheader(f"Suggested Category: {category}")

        tips = {
            "Foundation": [
                "Apply foundation in thin layers.",
                "Blend gently with a clean makeup sponge.",
                "Use less product where makeup looks heavy."
            ],
            "Eyeshadow": [
                "Start with a small amount of eyeshadow.",
                "Blend the edges with a clean brush.",
                "Build color gradually."
            ],
            "Eyeliner": [
                "Use small strokes along the lash line.",
                "Work slowly and carefully.",
                "Practice creating your preferred shape."
            ],
            "Blush": [
                "Start with a small amount of blush.",
                "Blend the edges gently.",
                "Build the color gradually."
            ],
            "Mascara": [
                "Remove excess product from the wand.",
                "Apply a light coat.",
                "Avoid sharing eye makeup."
            ],
            "Contour": [
                "Apply a small amount of product.",
                "Blend to soften harsh lines.",
                "Build the color gradually."
            ],
            "General": [
                "Start with clean makeup brushes.",
                "Use small amounts of makeup.",
                "Blend carefully."
            ]
        }

        for tip in tips.get(category, tips["General"]):
            st.write("✨ " + tip)

        # Find tutorial
        search = quote_plus(
            "beginner " + category + " makeup tutorial"
        )

        st.subheader("🎥 Makeup Tutorials")

        st.markdown(
            f"[Find tutorials on YouTube]"
            f"(https://www.youtube.com/results?search_query={search})"
        )

        st.caption(
            "Suggestions are based on similar examples "
            "in the makeup dataset. The uploaded photo "
            "is displayed but not analyzed by AI."
        )

# Show dataset
with st.expander("View Makeup Dataset"):
    st.dataframe(dataset)

st.divider()

st.caption("AI Beauty Assistant | Python + Streamlit")
