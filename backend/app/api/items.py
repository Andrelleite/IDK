from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from uuid import UUID
from datetime import date

from app.models.item import Item, ItemCreate, ItemUpdate
from app.services.supabase_client import get_supabase_client
from app.services.item_service import ItemService

router = APIRouter()


@router.get("/", response_model=List[Item])
async def get_items(
    household_id: UUID,
    category: Optional[str] = None,
    location: Optional[str] = None,
    expiring_soon: Optional[bool] = None,
    low_stock: Optional[bool] = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000)
):
    """Get all items with optional filters"""
    supabase = get_supabase_client()
    service = ItemService(supabase)
    
    items = await service.get_items(
        household_id=household_id,
        category=category,
        location=location,
        expiring_soon=expiring_soon,
        low_stock=low_stock,
        skip=skip,
        limit=limit
    )
    return items


@router.post("/", response_model=Item, status_code=201)
async def create_item(item: ItemCreate):
    """Create a new item"""
    supabase = get_supabase_client()
    service = ItemService(supabase)
    
    created_item = await service.create_item(item)
    return created_item


@router.get("/{item_id}", response_model=Item)
async def get_item(item_id: UUID):
    """Get a specific item by ID"""
    supabase = get_supabase_client()
    service = ItemService(supabase)
    
    item = await service.get_item(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.put("/{item_id}", response_model=Item)
async def update_item(item_id: UUID, item_update: ItemUpdate):
    """Update an item"""
    supabase = get_supabase_client()
    service = ItemService(supabase)
    
    updated_item = await service.update_item(item_id, item_update)
    if not updated_item:
        raise HTTPException(status_code=404, detail="Item not found")
    return updated_item


@router.delete("/{item_id}", status_code=204)
async def delete_item(item_id: UUID):
    """Delete an item"""
    supabase = get_supabase_client()
    service = ItemService(supabase)
    
    success = await service.delete_item(item_id)
    if not success:
        raise HTTPException(status_code=404, detail="Item not found")
    return None


@router.post("/{item_id}/consume")
async def consume_item(item_id: UUID, quantity: int = 1):
    """Mark item as consumed (reduces quantity)"""
    supabase = get_supabase_client()
    service = ItemService(supabase)
    
    item = await service.consume_item(item_id, quantity)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.get("/categories/list")
async def get_categories(household_id: UUID):
    """Get all unique categories for a household"""
    supabase = get_supabase_client()
    service = ItemService(supabase)
    
    categories = await service.get_categories(household_id)
    return {"categories": categories}
