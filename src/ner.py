import spacy
import re

# Load scispaCy NER model
try:
    nlp = spacy.load("en_ner_bc5cdr_md")
except Exception as e:
    raise RuntimeError("Make sure en_ner_bc5cdr_md is installed: python -m spacy download en_ner_bc5cdr_md") from e


def clean_entity(text: str) -> bool:
    """
    Filter out false positives:
    - Contains numbers
    - Too short (<3 chars)
    - Random OCR junk
    """
    if re.search(r"\d", text):  # skip if contains any number
        return False
    if len(text.strip()) < 3:
        return False
    return True


def extract_diseases(text: str):
    doc = nlp(text)
    diseases = []
    spans = []

    for ent in doc.ents:
        if ent.label_.lower() in {"disease", "disease_or_syndrome"}:
            if clean_entity(ent.text):
                diseases.append(ent.text.strip())
                spans.append({
                    "text": ent.text.strip(),
                    "start": ent.start_char,
                    "end": ent.end_char,
                    "label": ent.label_
                })

    return list(set(diseases)), spans, "scispacy_en_ner_bc5cdr_md"
