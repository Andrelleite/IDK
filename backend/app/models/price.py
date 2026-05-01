from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from uuid import UUID


class PriceBase(BaseModel):
    """Base price model"""
    item_name: str = Field(..., min_length=1, max_length=200)
    barcode: Optional[str] = None
    price: float = Field(..., ge=0)
    unit: Optional[str] = None
    store_id: Optional[UUID] = None
    store_name: Optional[str] = None


class PriceCreate(PriceBase):
    """Create price record"""
    pass


class Price(PriceBase):
    """Price response"""
    id: UUID
    recorded_at: datetime
    
    class Config:
        from_attributes = True


class PriceHistory(BaseModel):
    """Price history for an item"""
    item_name: str
    barcode: Optional[str] = None
    prices: List[Price]
    lowest_price: float
    highest_price: float
    average_price: float
    best_store: Optional[str] = None


class PriceComparison(BaseModel):
    """Price comparison across stores"""
    item_name: str
    barcode: Optional[str] = None
    stores: List[dict]  # {store_name, price, recorded_at}
    best_deal: Optional[dict] = None
    potential_savings: float = 0.0
