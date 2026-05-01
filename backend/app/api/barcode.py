from fastapi import APIRouter, HTTPException
from typing import Optional

from app.models.item import BarcodeProductInfo
from app.services.barcode_service import BarcodeService

router = APIRouter()


@router.get("/lookup/{barcode}", response_model=BarcodeProductInfo)
async def lookup_barcode(barcode: str):
    """Look up product information by barcode"""
    service = BarcodeService()
    
    product_info = await service.lookup_barcode(barcode)
    if not product_info:
        raise HTTPException(
            status_code=404,
            detail="Product not found in database. You can add it manually."
        )
    return product_info


@router.post("/scan")
async def scan_and_add(barcode: str, household_id: str):
    """Scan a barcode and add item to inventory"""
    service = BarcodeService()
    
    # Look up product info
    product_info = await service.lookup_barcode(barcode)
    
    # Return product info for user to confirm/edit before adding
    return {
        "barcode": barcode,
        "product_info": product_info,
        "message": "Product found. Please confirm details before adding to inventory."
    }
