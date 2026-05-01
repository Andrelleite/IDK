from fastapi import APIRouter, HTTPException
from typing import List
from uuid import UUID

from app.models.shopping_list import (
    ShoppingList, ShoppingListCreate, ShoppingListUpdate,
    ShoppingListItem, ShoppingListItemCreate, ShoppingListItemUpdate
)
from app.services.supabase_client import get_supabase_client
from app.services.shopping_list_service import ShoppingListService

router = APIRouter()


@router.get("/", response_model=List[ShoppingList])
async def get_shopping_lists(household_id: UUID):
    """Get all shopping lists for a household"""
    supabase = get_supabase_client()
    service = ShoppingListService(supabase)
    
    lists = await service.get_shopping_lists(household_id)
    return lists


@router.post("/", response_model=ShoppingList, status_code=201)
async def create_shopping_list(shopping_list: ShoppingListCreate, user_id: UUID):
    """Create a new shopping list"""
    supabase = get_supabase_client()
    service = ShoppingListService(supabase)
    
    created_list = await service.create_shopping_list(shopping_list, user_id)
    return created_list


@router.get("/{list_id}", response_model=ShoppingList)
async def get_shopping_list(list_id: UUID):
    """Get a specific shopping list"""
    supabase = get_supabase_client()
    service = ShoppingListService(supabase)
    
    shopping_list = await service.get_shopping_list(list_id)
    if not shopping_list:
        raise HTTPException(status_code=404, detail="Shopping list not found")
    return shopping_list


@router.put("/{list_id}", response_model=ShoppingList)
async def update_shopping_list(list_id: UUID, list_update: ShoppingListUpdate):
    """Update a shopping list"""
    supabase = get_supabase_client()
    service = ShoppingListService(supabase)
    
    updated_list = await service.update_shopping_list(list_id, list_update)
    if not updated_list:
        raise HTTPException(status_code=404, detail="Shopping list not found")
    return updated_list


@router.delete("/{list_id}", status_code=204)
async def delete_shopping_list(list_id: UUID):
    """Delete a shopping list"""
    supabase = get_supabase_client()
    service = ShoppingListService(supabase)
    
    success = await service.delete_shopping_list(list_id)
    if not success:
        raise HTTPException(status_code=404, detail="Shopping list not found")
    return None


# Shopping List Items
@router.post("/{list_id}/items", response_model=ShoppingListItem, status_code=201)
async def add_list_item(list_id: UUID, item: ShoppingListItemCreate):
    """Add an item to a shopping list"""
    supabase = get_supabase_client()
    service = ShoppingListService(supabase)
    
    created_item = await service.add_list_item(list_id, item)
    return created_item


@router.put("/{list_id}/items/{item_id}", response_model=ShoppingListItem)
async def update_list_item(list_id: UUID, item_id: UUID, item_update: ShoppingListItemUpdate):
    """Update a shopping list item"""
    supabase = get_supabase_client()
    service = ShoppingListService(supabase)
    
    updated_item = await service.update_list_item(item_id, item_update)
    if not updated_item:
        raise HTTPException(status_code=404, detail="Item not found")
    return updated_item


@router.delete("/{list_id}/items/{item_id}", status_code=204)
async def delete_list_item(list_id: UUID, item_id: UUID):
    """Delete a shopping list item"""
    supabase = get_supabase_client()
    service = ShoppingListService(supabase)
    
    success = await service.delete_list_item(item_id)
    if not success:
        raise HTTPException(status_code=404, detail="Item not found")
    return None


@router.post("/{list_id}/items/{item_id}/toggle")
async def toggle_list_item(list_id: UUID, item_id: UUID):
    """Toggle checked status of a shopping list item"""
    supabase = get_supabase_client()
    service = ShoppingListService(supabase)
    
    item = await service.toggle_item_checked(item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item
