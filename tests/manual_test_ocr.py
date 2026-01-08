import numpy as np
from paddleocr import PaddleOCR  # type: ignore


def test_ocr_initialization():
    try:
        print("Initializing PaddleOCR...")
        ocr = PaddleOCR(use_angle_cls=True, lang="en")
        print("Initialization success.")

        # Create a dummy image
        img = np.zeros((100, 100, 3), dtype=np.uint8)

        print("Running OCR...")
        result = ocr.ocr(img)
        print("OCR success.")
        print(result)
        return True
    except Exception as e:
        print(f"Error: {e}")
        import traceback

        traceback.print_exc()
        return False


if __name__ == "__main__":
    test_ocr_initialization()
