from PIL import Image
import pytesseract
from io import BytesIO
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Basic OCR using Tesseract (works for simple handwriting or printed text)
def ocr_image(image_bytes: bytes) -> str:
    try:
        # Load image
        img = Image.open(BytesIO(image_bytes)).convert("L")  # Convert to grayscale

        # Run OCR
        text = pytesseract.image_to_string(img)

        # Clean up whitespace
        text = text.strip()

        # Return OCR result
        return text if text else "[No text detected]"
    except Exception as e:
        return f"[OCR Error: {str(e)}]"
