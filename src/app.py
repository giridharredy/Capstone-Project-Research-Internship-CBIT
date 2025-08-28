import io
import json
from pathlib import Path

import streamlit as st
import pandas as pd

from .ocr import ocr_image_to_text
from .ner import extract_diseases

st.set_page_config(page_title="Disease Name Recognition", layout="centered")

st.title("🩺 Disease Name Recognition from Prescription")
st.write("Upload a prescription image (jpg/png) or paste text. The app will OCR (if needed) and extract disease names using a biomedical NER model.")

tab1, tab2 = st.tabs(["Image Upload", "Paste Text"])

with tab1:
    uploaded = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
    if uploaded is not None:
        bytes_data = uploaded.read()
        img_bytes = io.BytesIO(bytes_data)
        st.image(img_bytes, caption="Uploaded image preview", use_column_width=True)
        temp_path = Path(st.secrets.get("TEMP_IMG_PATH", "temp_upload.jpg"))
        temp_path.write_bytes(bytes_data)
        if st.button("Run OCR + Extract Diseases"):
            with st.spinner("Processing..."):
                text = ocr_image_to_text(str(temp_path))
                ner = extract_diseases(text)
                st.subheader("OCR Text")
                st.text_area("Extracted Text", text, height=200)
                st.subheader("Diseases")
                st.write(", ".join(ner["diseases"]) or "—")
                spans_df = pd.DataFrame(ner["spans"])
                if not spans_df.empty:
                    st.dataframe(spans_df)
                result = {"text": text, **ner}
                Path("outputs").mkdir(exist_ok=True)
                out_json = Path("outputs/result_streamlit.json")
                out_json.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
                st.success(f"Saved results to {out_json}")

with tab2:
    text_in = st.text_area("Paste text here", height=200, placeholder="e.g., Patient diagnosed with dengue and migraine.")
    if st.button("Extract Diseases from Text"):
        with st.spinner("Extracting..."):
            ner = extract_diseases(text_in)
            st.subheader("Diseases")
            st.write(", ".join(ner["diseases"]) or "—")
            spans_df = pd.DataFrame(ner["spans"])
            if not spans_df.empty:
                st.dataframe(spans_df)
            result = {"text": text_in, **ner}
            Path("outputs").mkdir(exist_ok=True)
            out_json = Path("outputs/result_text.json")
            out_json.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
            st.success(f"Saved results to {out_json}")
