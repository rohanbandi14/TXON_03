
import streamlit as st
import easyocr
import numpy as np
import os
import io
import hashlib

from PIL import Image, UnidentifiedImageError
from dotenv import load_dotenv
from google import genai
from pathlib import Path

# ----------------------------------
# 1. Configuration
# ----------------------------------

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env", override=True)

API_KEY = os.getenv("GEMINI_API_KEY")

st.set_page_config(
    page_title="Hera | Image Intelligence",
    page_icon="🔍",
    layout="wide"
)

# ----------------------------------
# 2. Session state
# ----------------------------------

if "uploader_key" not in st.session_state:
    st.session_state["uploader_key"] = 0

if "analysis_done" not in st.session_state:
    st.session_state["analysis_done"] = False

# ----------------------------------
# 3. Initialize services
# ----------------------------------

@st.cache_resource
def load_ocr_reader():
    return easyocr.Reader(["en"], gpu=False)


@st.cache_resource
def get_gemini_client(api_key):
    return genai.Client(api_key=api_key)


# ----------------------------------
# 4. Styling
# ----------------------------------

st.markdown("""
<style>
.main-title {
    font-size: 36px;
    font-weight: 700;
    margin-bottom: 5px;
}

.subtitle {
    color: #888888;
    font-size: 16px;
    margin-bottom: 25px;
}

.stButton button {
    width: 100%;
    border-radius: 8px;
    font-weight: 600;
}
</style>
""", unsafe_allow_html=True)


# ----------------------------------
# 5. Header
# ----------------------------------

st.markdown(
    '<div class="main-title">🔍 Hera Image Intelligence</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'AI-powered image understanding and text extraction.'
    '</div>',
    unsafe_allow_html=True
)

st.divider()


# ----------------------------------
# 6. API status
# ----------------------------------

if API_KEY:
    st.success("Gemini API connected")
else:
    st.error("Gemini API key not found. Check your .env file.")


# ----------------------------------
# 7. Image upload
# ----------------------------------

st.subheader("Upload Image")

uploaded_file = st.file_uploader(
    "Choose an image to analyze",
    type=["jpg", "jpeg", "png"],
    key=f"image_uploader_{st.session_state['uploader_key']}"
)


# ----------------------------------
# 8. Process uploaded image
# ----------------------------------

if uploaded_file:

    image_bytes = uploaded_file.getvalue()

    # Identify the exact uploaded image
    image_hash = hashlib.sha256(image_bytes).hexdigest()

    try:
        image = Image.open(
            io.BytesIO(image_bytes)
        ).convert("RGB")

    except (UnidentifiedImageError, OSError, ValueError):

        st.error(
            "Unable to open this image. "
            "Please upload a valid JPG, JPEG or PNG file."
        )
        st.stop()

    # Check whether the uploaded image has changed
    previous_hash = st.session_state.get("analysis_file_hash")

    if previous_hash != image_hash:
        st.session_state["analysis_done"] = False

    # ----------------------------------
    # 9. Two-column layout
    # ----------------------------------

    col1, col2 = st.columns(2)

    # LEFT: Image preview
    with col1:

        st.subheader("Image Preview")

        st.image(
            image,
            caption=uploaded_file.name,
            use_container_width=True
        )

    # RIGHT: Analysis
    with col2:

        st.subheader("Image Analysis")

        if st.button(
            "🚀 Analyze Image",
            type="primary"
        ):

            extracted_text = ""
            description = ""

            # OCR
            try:

                with st.spinner("Extracting text using EasyOCR..."):

                    reader = load_ocr_reader()

                    image_array = np.array(image)

                    results = reader.readtext(image_array)

                    extracted_text = "\n".join(
                        [result[1] for result in results]
                    )

                    if not extracted_text.strip():
                        extracted_text = (
                            "No readable text found in this image."
                        )

            except Exception as e:

                extracted_text = f"OCR Error: {str(e)}"

            # Gemini image description
            try:

                if not API_KEY:
                    raise ValueError("Gemini API key is missing.")

                with st.spinner("Generating AI image description..."):

                    client = get_gemini_client(API_KEY)

                    prompt = """
                    Analyze the uploaded image and provide a clear,
                    informative description.

                    Explain:
                    1. Main subjects and objects.
                    2. Background and surroundings.
                    3. Colors and visual appearance.
                    4. Important details visible in the image.

                    If it is a screenshot, explain what the
                    application or content displays.

                    If it is a photograph, describe the scene.

                    If it contains text, mention its general purpose.

                    Avoid inventing details that cannot be seen.
                    Use clear and natural language.
                    """

                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=[prompt, image]
                    )

                    description = (
                        response.text or "No description generated."
                    )

            except Exception as e:

                description = f"AI Description Error: {str(e)}"

            # Save results for this exact image
            st.session_state["ocr_result"] = extracted_text
            st.session_state["ai_result"] = description
            st.session_state["analysis_file_hash"] = image_hash
            st.session_state["analysis_done"] = True

        # ----------------------------------
        # 10. Display results
        # ----------------------------------

        if (
            st.session_state.get("analysis_done", False)
            and st.session_state.get("analysis_file_hash") == image_hash
        ):

            st.divider()

            st.markdown("### Analysis Results")

            ocr_result = st.session_state["ocr_result"]
            ai_result = st.session_state["ai_result"]

            tab1, tab2 = st.tabs([
                "📝 Extracted Text",
                "🤖 AI Description"
            ])

            with tab1:

                st.text_area(
                    "Recognized Text",
                    value=ocr_result,
                    height=220
                )

            with tab2:

                if ai_result.startswith("AI Description Error:"):
                    st.error(ai_result)
                else:
                    st.write(ai_result)

            # Download report
            report = f"""
HERA IMAGE INTELLIGENCE
=======================

IMAGE: {uploaded_file.name}

EXTRACTED TEXT
--------------

{ocr_result}


AI IMAGE DESCRIPTION
--------------------

{ai_result}
"""

            st.download_button(
                label="⬇️ Download Analysis Report",
                data=report,
                file_name="hera_image_analysis.txt",
                mime="text/plain"
            )

        else:

            st.info(
                "Upload an image and click Analyze Image "
                "to see the results here."
            )

        # ----------------------------------
        # 11. Clear / Reset
        # ----------------------------------

        if st.button("🗑️ Clear Image and Results"):

            st.session_state["analysis_done"] = False
            st.session_state.pop("analysis_file_hash", None)
            st.session_state.pop("ocr_result", None)
            st.session_state.pop("ai_result", None)

            # Reset the uploader
            st.session_state["uploader_key"] += 1

            st.rerun()


# ----------------------------------
# 12. Footer
# ----------------------------------

st.divider()

st.caption(
    "Hera Image Intelligence | "
    "Powered by EasyOCR and Google Gemini"
)
