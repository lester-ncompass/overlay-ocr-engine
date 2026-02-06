import io
import re

import numpy as np
from paddleocr import PaddleOCR  # type: ignore
from PIL import Image

from src.models.ocr import BBox, OCRBox, OCRProductResponse, OCRResponse


class OCRService:
    def __init__(self):
        # Initialize PaddleOCR once (important for speed)
        # Set lang="en" for English
        print("Initializing PaddleOCR...")
        self.ocr = PaddleOCR(use_angle_cls=True, lang="en")
        print("PaddleOCR Initialized.")

    def poly_to_bbox(self, poly) -> BBox:
        """
        PaddleOCR returns polygon points: [[x1,y1],[x2,y2],[x3,y3],[x4,y4]]
        Convert to axis-aligned bbox.
        """
        xs = [p[0] for p in poly]
        ys = [p[1] for p in poly]
        return BBox(
            x0=float(min(xs)), y0=float(min(ys)), x1=float(max(xs)), y1=float(max(ys))
        )

    def clean_text(self, text: str) -> str:
        """
        Inserts a space between a lowercase letter and a following uppercase letter.
        Example: "AssortedVarieties" -> "Assorted Varieties"
        """
        if not text:
            return text
        return re.sub(r"(?<=[a-z])(?=[A-Z])", " ", text)

    def process_image(self, file_content: bytes) -> OCRResponse:
        """
        Processes an image from bytes, performs OCR using PaddleOCR,
        and returns structured OCR data including cleaned text and bounding boxes.
        """

        # Read image
        img = Image.open(io.BytesIO(file_content)).convert("RGB")
        w, h = img.size
        np_img = np.array(img)

        # PaddleOCR inference
        # result format: [ [ (poly, (text, conf)), ... ] ]
        result = self.ocr.ocr(np_img)

        boxes = []
        if result and len(result) > 0 and result[0] is not None:
            for item in result[0]:
                if not item:
                    continue

                poly = item[0]
                text = item[1][0]
                conf = float(item[1][1])

                if text and text.strip():
                    cleaned_text = self.clean_text(text)
                    bbox = self.poly_to_bbox(poly)
                    boxes.append(OCRBox(text=cleaned_text, confidence=conf, bbox=bbox))

        return OCRResponse(imageWidth=w, imageHeight=h, boxes=boxes)

    def process_product_image(self, file_content: bytes) -> OCRProductResponse:
        """
        Processes an image from bytes, performs OCR using PaddleOCR,
        and returns clean text.
        """

        # Read image
        img = Image.open(io.BytesIO(file_content)).convert("RGB")
        w, h = img.size
        np_img = np.array(img)

        # PaddleOCR inference
        # result format: [ [ (poly, (text, conf)), ... ] ]
        result = self.ocr.ocr(np_img)

        processed_text = ""
        if result and len(result) > 0 and result[0] is not None:
            for item in result[0]:
                if not item:
                    continue
                text = item[1][0]

                if text and text.strip():
                    print("Texts: ", text)
                    cleaned_text = self.clean_text(text)
                    processed_text += cleaned_text + " "

        return OCRProductResponse(text=processed_text)


# Global instance
ocr_service = OCRService()
