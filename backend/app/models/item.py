from pydantic import BaseModel, Field
from typing import Optional
from datetime import date, datetime
from uuid import UUID


class ItemBase(BaseModel):
    """Base item model"""
    name: str = Field(..., min_length=1, max_length=200)
    barcode: Optional[str] = None
    category: Optional[str] = None
    quantity: int = Field(default=1, ge=0)
    unit: Optional[str] = "piece"
    expiration_date: Optional[date] = None
    purchase_date: Optional[date] = None
    purchase_price: Optional[float] = Field(None, ge=0)
    store_name: Optional[str] = None
    location: Optional[str] = "pantry"  # pantry, fridge, freezer
    image_url: Optional[str] = None
    notes: Optional[str] = None


class ItemCreate(ItemBase):
    """Create item request"""
    household_id: UUID


class ItemUpdate(BaseModel):
    """Update item request"""
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    barcode: Optional[str] = None
    category: Optional[str] = None
    quantity: Optional[int] = Field(None, ge=0)
    unit: Optional[str] = None
    expiration_date: Optional[date] = None
    purchase_date: Optional[date] = None
    purchase_price: Optional[float] = Field(None, ge=0)
    store_name: Optional[str] = None
    location: Optional[str] = None
    image_url: Optional[str] = None
    notes: Optional[str] = None


class Item(ItemBase):
    """Item response model"""
    id: UUID
    household_id: UUID
    created_at: datetime
    updated_at: datetime
    
    # Computed fields
    days_until_expiration: Optional[int] = None
    is_low_stock: bool = False
    
    class Config:
        from_attributes = True


class BarcodeProductInfo(BaseModel):
    """Product info from barcode lookup"""
    barcode: str
    name: Optional[str] = None
    brand: Optional[str] = None
    category: Optional[str] = None
    image_url: Optional[str] = None
    description: Optional[str] = None
