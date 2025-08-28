import os
import cv2
import numpy as np
import pytesseract
from PIL import Image
from dotenv import load_dotenv

load_dotenv()

def _resolve_tesseract_path():
    cmd = os.getenv("TESSERACT_CMD")
    if cmd and os.path.exists(cmd):
        pytesseract.pytesseract.tesseract_cmd = cmd

def preprocess_image(image_path: str) -> np.ndarray:
    """Load and preprocess the image for better OCR:
    - grayscale
    - denoise
    - adaptive threshold
    - slight dilation to connect characters
    """
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"Could not read image: {image_path}")
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.medianBlur(gray, 3)
    thr = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                cv2.THRESH_BINARY, 31, 10)
    kernel = np.ones((1, 1), np.uint8)
    proc = cv2.dilate(thr, kernel, iterations=1)
    return proc

def ocr_image_to_text(image_path: str, lang: str = "eng") -> str:
    _resolve_tesseract_path()
    proc = preprocess_image(image_path)
    pil_img = Image.fromarray(proc)
    custom_config = r'--oem 3 --psm 6'
    text = pytesseract.image_to_string(pil_img, lang=lang, config=custom_config)
    return text
