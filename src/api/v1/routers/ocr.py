from fastapi import APIRouter, File, UploadFile

from src.models.ocr import OCRProductResponse, OCRResponse
from src.services.ocr_service import ocr_service

router = APIRouter()


@router.post("", response_model=OCRResponse)
async def ocr_image(file: UploadFile = File(...)):
    """
    Accepts a PNG/JPG upload and returns bounding boxes + text.
    """
    content = await file.read()
    return ocr_service.process_image(content)


@router.post("/product", response_model=OCRProductResponse)
async def ocr_product_image(file: UploadFile = File(...)):
    """
    Accepts a PNG/JPG upload and returns the text of the product.
    """
    content = await file.read()
    return ocr_service.process_product_image(content)
