from typing import List

from pydantic import BaseModel


class BBox(BaseModel):
    x0: float
    y0: float
    x1: float
    y1: float


class OCRBox(BaseModel):
    text: str
    confidence: float
    bbox: BBox


class OCRResponse(BaseModel):
    imageWidth: int
    imageHeight: int
    boxes: List[OCRBox]


class OCRProductResponse(BaseModel):
    text: str
