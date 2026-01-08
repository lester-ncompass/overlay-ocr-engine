from fastapi import APIRouter, File, UploadFile

from src.models.ocr import OCRResponse
from src.services.ocr_service import ocr_service

router = APIRouter()


@router.post("", response_model=OCRResponse)
async def ocr_image(file: UploadFile = File(...)):
    """
    Accepts a PNG/JPG upload and returns bounding boxes + text.
    """
    content = await file.read()
    return ocr_service.process_image(content)
