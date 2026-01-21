import fitz  # PyMuPDF
from PIL import Image
import io

def pdf_to_images(pdf_bytes: bytes):
    images = []
    pdf = fitz.open(stream=pdf_bytes, filetype="pdf")

    for page_index in range(len(pdf)):
        page = pdf[page_index]
        pix = page.get_pixmap()

        # Convert pixmap to PNG bytes
        img_bytes = pix.tobytes("png")
        img = Image.open(io.BytesIO(img_bytes))
        images.append(img)

    pdf.close()
    return images



