# Disease Name Recognition from Doctor's Prescription

End-to-end project that:
1) Performs OCR on uploaded prescription images.
2) Extracts disease names using a biomedical NER model (SciSpaCy `en_ner_bc5cdr_md`).
3) Provides both a CLI and a Streamlit app.

## Quick Start

### 1) Prerequisites
- **Python 3.9–3.11** recommended.
- **Tesseract OCR** must be installed on your system (CLI tool).  
  - Windows: https://github.com/UB-Mannheim/tesseract/wiki
  - macOS (Homebrew): `brew install tesseract`
  - Ubuntu/Debian: `sudo apt-get update && sudo apt-get install -y tesseract-ocr`

> If Tesseract is installed in a non-default path (especially on Windows), set it in `.env` (see below).

### 2) Create & Activate a Virtual Environment
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
```

### 3) Install Requirements (takes a few minutes)
```bash
pip install -r requirements.txt
```

> Note: The SciSpaCy model (`en_ner_bc5cdr_md`) is pinned and will be installed from the provided URL in `requirements.txt`.

### 4) (Optional) Configure Environment
Create a `.env` file in the project root to set Tesseract path if needed:
```
# Example (Windows)
TESSERACT_CMD=C:\Program Files\Tesseract-OCR\tesseract.exe
```

### 5) Run the CLI
```bash
python -m src.pipeline --image sample_data/example_prescription.jpg --out outputs/result.json
```
or if you already have text:
```bash
python -m src.pipeline --text "Patient diagnosed with dengue and migraine." --out outputs/result.json
```

### 6) Run the Streamlit App
```bash
streamlit run src/app.py
```
Then open the local URL that Streamlit prints out.

---

## Project Structure
```
.
├─ requirements.txt
├─ README.md
├─ .env.example
├─ src/
│  ├─ ocr.py           # Image preprocessing + Tesseract OCR
│  ├─ ner.py           # Disease NER via SciSpaCy
│  ├─ pipeline.py      # CLI to run OCR → NER
│  └─ app.py           # Streamlit UI
├─ sample_data/
│  └─ example_prescription.jpg  # Put your images here (placeholder file is a blank stub).
├─ outputs/            # OCR text & extracted diseases saved here
└─ tests/
   └─ test_smoke.py    # Quick smoke test for imports
```

## Notes & Tips
- For messy images, try scanning or taking a clearer photo; OCR quality directly impacts NER quality.
- The `en_ner_bc5cdr_md` model recognizes **DISEASE** and **CHEMICAL** entities; this project filters to **DISEASE** only.
- If you cannot install SciSpaCy (restricted env), the app falls back to a simple dictionary-based disease matcher defined in `ner.py` (limited accuracy).

## License
MIT (for this scaffold). Ensure you have rights to any clinical data you process.
