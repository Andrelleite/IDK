from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from uuid import UUID


class StoreBase(BaseModel):
    """Base store model"""
    name: str = Field(..., min_length=1, max_length=200)
    address: Optional[str] = None
    phone: Optional[str] = None
    website: Optional[str] = None


class StoreCreate(StoreBase):
    """Create store"""
    pass


class StoreUpdate(BaseModel):
    """Update store"""
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    address: Optional[str] = None
    phone: Optional[str] = None
    website: Optional[str] = None


class Store(StoreBase):
    """Store response"""
    id: UUID
    created_by: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True
