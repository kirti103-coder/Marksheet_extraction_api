import pytesseract
from PIL import Image

class OCRService:
    @staticmethod
    def extract_text_with_boxes(img: Image.Image):
        data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)
        results = []
        for i in range(len(data['text'])):
            if data['text'][i].strip() != "":
                results.append({
                    "text": data['text'][i],
                    "bbox": {
                        "x": data['left'][i],
                        "y": data['top'][i],
                        "width": data['width'][i],
                        "height": data['height'][i]
                    },
                    "conf": float(data['conf'][i]) / 100.0
                })
        return results


