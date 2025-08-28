🩺 Disease Name Recognition from Doctor's Prescription

End-to-end project that:

Performs OCR on prescription images.

Extracts disease names using a biomedical NER model (scispacy_en_ner_bc5cdr_md).

Supports both a Command Line Interface (CLI) and a Streamlit Web App.

🚀 Quick Start
1. Prerequisites

Python 3.9–3.11 (recommended).

Tesseract OCR installed:

Windows → Download installer

macOS → brew install tesseract

Ubuntu/Debian → sudo apt-get update && sudo apt-get install -y tesseract-ocr

👉 If Tesseract is installed in a non-default path (Windows users especially), set it in a .env file.

2. Create & Activate Virtual Environment
python -m venv .venv

# Windows:
.venv\Scripts\activate

# macOS/Linux:
source .venv/bin/activate

3. Install Dependencies
pip install -r requirements.txt


⚠️ The SciSpaCy model (en_ner_bc5cdr_md) will be installed automatically (large download).

4. Configure Environment (Optional)

Create a .env file if Tesseract isn’t in PATH:

# Example (Windows)
TESSERACT_CMD=C:\Program Files\Tesseract-OCR\tesseract.exe

5. Run via CLI

Process any prescription image placed in sample_data/:

python -m src.pipeline --image sample_data/<your_image>.png --out outputs/result.json


Or run directly on plain text (skips OCR):

python -m src.pipeline --text "Patient diagnosed with dengue and migraine." --out outputs/result.json

6. Run Streamlit App

Launch the interactive web app:

streamlit run src/app.py


Upload your prescription image in the browser → extracted diseases will be displayed instantly.

📂 Project Structure
.
├─ requirements.txt          # Dependencies
├─ README.md                 # Project docs
├─ .env.example              # Example env file for Tesseract
├─ src/
│  ├─ ocr.py                 # Image → Text (Tesseract OCR)
│  ├─ ner.py                 # NER using SciSpaCy
│  ├─ pipeline.py            # CLI pipeline
│  └─ app.py                 # Streamlit app
├─ sample_data/
│  └─ <your_prescriptions>.jpg|png  # Place multiple images here
├─ outputs/
│  └─ result.json            # Output file (diseases + OCR text)
└─ tests/
   └─ test_smoke.py          # Import sanity check

📸 Example Run
python -m src.pipeline --image sample_data/prescription1.png --out outputs/result.json


Console output:

✅ Diseases Found:
- Fever
- Malaria
- Headache


And the outputs/result.json will contain full OCR text + detected diseases.

Screenshots

<img width="1725" height="923" alt="Screenshot 2025-08-28 223540" src="https://github.com/user-attachments/assets/20360d77-16c2-4f26-982b-362b9d8d8668" />


📜 License

MIT (for this scaffold). Ensure you have rights to any clinical data you process.
