from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from uuid import UUID
from datetime import datetime, timedelta

from app.models.price import Price, PriceCreate, PriceHistory, PriceComparison
from app.services.supabase_client import get_supabase_client
from app.services.price_service import PriceService

router = APIRouter()


@router.get("/", response_model=List[Price])
async def get_prices(
    item_name: Optional[str] = None,
    barcode: Optional[str] = None,
    store_id: Optional[UUID] = None,
    days: int = Query(30, ge=1, le=365)
):
    """Get price history with optional filters"""
    supabase = get_supabase_client()
    service = PriceService(supabase)
    
    prices = await service.get_prices(
        item_name=item_name,
        barcode=barcode,
        store_id=store_id,
        days=days
    )
    return prices


@router.post("/", response_model=Price, status_code=201)
async def record_price(price: PriceCreate):
    """Record a new price"""
    supabase = get_supabase_client()
    service = PriceService(supabase)
    
    recorded_price = await service.record_price(price)
    return recorded_price


@router.get("/history/{item_name}", response_model=PriceHistory)
async def get_price_history(item_name: str, days: int = Query(30, ge=1, le=365)):
    """Get price history for a specific item"""
    supabase = get_supabase_client()
    service = PriceService(supabase)
    
    history = await service.get_price_history(item_name, days)
    if not history:
        raise HTTPException(status_code=404, detail="No price history found")
    return history


@router.get("/compare", response_model=PriceComparison)
async def compare_prices(item_name: str, barcode: Optional[str] = None):
    """Compare prices across different stores"""
    supabase = get_supabase_client()
    service = PriceService(supabase)
    
    comparison = await service.compare_prices(item_name, barcode)
    if not comparison:
        raise HTTPException(status_code=404, detail="No price data found")
    return comparison


@router.get("/best-deals")
async def get_best_deals(household_id: UUID, limit: int = Query(10, ge=1, le=50)):
    """Get best deals based on price history"""
    supabase = get_supabase_client()
    service = PriceService(supabase)
    
    deals = await service.get_best_deals(household_id, limit)
    return {"deals": deals}
