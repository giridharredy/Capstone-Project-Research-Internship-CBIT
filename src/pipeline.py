# src/pipeline.py
import argparse
import json
from pathlib import Path

from src.ocr import ocr_image_to_text
from src.ner import extract_diseases


def clean_ocr_text(text: str) -> str:
    """
    Basic OCR cleanup to reduce noise before NER.
    Removes weird characters and normalizes spaces.
    """
    if not text:
        return ""
    import re
    text = re.sub(r"[^a-zA-Z0-9\s:/.,()-]", " ", text)  # keep common medical chars
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def rule_based_disease_fallback(text: str) -> list[str]:
    """
    Simple keyword-based fallback for diseases.
    Looks inside Diagnosis/Complaints sections.
    Extend with more rules as needed.
    """
    import re
    diseases = []

    # Capture lines after "Diagnosis" or "Complaints"
    for section in re.findall(r"(Diagnosis.*|Complaints.*)", text, flags=re.IGNORECASE):
        # naive token split
        tokens = re.split(r"[ ,;:()\n]", section)
        for tok in tokens:
            tok = tok.strip().lower()
            if not tok:
                continue
            # You can grow this dictionary
            if tok in {"malaria", "dengue", "typhoid", "fever", "headache"}:
                diseases.append(tok.capitalize())

    return list(set(diseases))  # unique list


def main():
    parser = argparse.ArgumentParser(description="Disease NER from prescriptions")
    parser.add_argument("--image", type=str, help="Path to input prescription image")
    parser.add_argument("--text", type=str, help="Path to raw text file (optional)")
    parser.add_argument("--out", type=str, default="outputs/result.json", help="Output JSON file")
    args = parser.parse_args()

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)

    text = None
    if args.text:
        text = Path(args.text).read_text(encoding="utf-8")
    elif args.image:
        text = ocr_image_to_text(args.image)

    text = clean_ocr_text(text or "")

    # Run NER
    diseases, spans, engine = extract_diseases(text)

    # Rule-based fallback if nothing found
    if not diseases:
        fallback = rule_based_disease_fallback(text)
        if fallback:
            diseases.extend(fallback)

    result = {
        "text": text,
        "diseases": diseases,
        "spans": spans,
        "engine": engine,
    }

    out.write_text(json.dumps(result, indent=2, ensure_ascii=False))
    print(f"Saved: {out}")
    print(json.dumps(result, indent=2, ensure_ascii=False))

    # ✅ Print only diseases clearly
    if result["diseases"]:
        print("\n✅ Diseases Found:")
        for d in result["diseases"]:
            print("-", d)
    else:
        print("\n⚠️ No diseases found in the text.")


if __name__ == "__main__":
    main()
