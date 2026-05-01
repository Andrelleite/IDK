from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from uuid import UUID
from enum import Enum


class Priority(str, Enum):
    """Item priority"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class ShoppingListItemBase(BaseModel):
    """Base shopping list item"""
    name: str = Field(..., min_length=1, max_length=200)
    quantity: int = Field(default=1, ge=0)
    unit: Optional[str] = "piece"
    checked: bool = False
    priority: Priority = Priority.MEDIUM
    category: Optional[str] = None
    estimated_price: Optional[float] = Field(None, ge=0)
    notes: Optional[str] = None


class ShoppingListItemCreate(ShoppingListItemBase):
    """Create shopping list item"""
    pass


class ShoppingListItemUpdate(BaseModel):
    """Update shopping list item"""
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    quantity: Optional[int] = Field(None, ge=0)
    unit: Optional[str] = None
    checked: Optional[bool] = None
    priority: Optional[Priority] = None
    category: Optional[str] = None
    estimated_price: Optional[float] = Field(None, ge=0)
    notes: Optional[str] = None


class ShoppingListItem(ShoppingListItemBase):
    """Shopping list item response"""
    id: UUID
    list_id: UUID
    created_at: datetime
    
    class Config:
        from_attributes = True


class ShoppingListBase(BaseModel):
    """Base shopping list"""
    name: str = Field(..., min_length=1, max_length=200)


class ShoppingListCreate(ShoppingListBase):
    """Create shopping list"""
    household_id: UUID


class ShoppingListUpdate(BaseModel):
    """Update shopping list"""
    name: Optional[str] = Field(None, min_length=1, max_length=200)


class ShoppingList(ShoppingListBase):
    """Shopping list response"""
    id: UUID
    household_id: UUID
    created_by: UUID
    created_at: datetime
    items: List[ShoppingListItem] = []
    
    # Computed fields
    total_items: int = 0
    checked_items: int = 0
    estimated_total: float = 0.0
    
    class Config:
        from_attributes = True
