from typing import List, Optional
from uuid import UUID
from datetime import datetime
from supabase import Client

from app.models.shopping_list import (
    ShoppingList, ShoppingListCreate, ShoppingListUpdate,
    ShoppingListItem, ShoppingListItemCreate, ShoppingListItemUpdate
)


class ShoppingListService:
    """Service for managing shopping lists"""
    
    def __init__(self, supabase: Client):
        self.supabase = supabase
    
    async def get_shopping_lists(self, household_id: UUID) -> List[ShoppingList]:
        """Get all shopping lists for a household"""
        result = self.supabase.table("shopping_lists")\
            .select("*")\
            .eq("household_id", str(household_id))\
            .order("created_at", desc=True)\
            .execute()
        
        # Enrich each list with items
        enriched_lists = []
        for list_data in result.data:
            enriched_list = await self._enrich_list(list_data)
            enriched_lists.append(enriched_list)
        
        return enriched_lists
    
    async def get_shopping_list(self, list_id: UUID) -> Optional[ShoppingList]:
        """Get a single shopping list by ID"""
        result = self.supabase.table("shopping_lists")\
            .select("*")\
            .eq("id", str(list_id))\
            .execute()
        
        if not result.data:
            return None
        
        return await self._enrich_list(result.data[0])
    
    async def create_shopping_list(
        self,
        shopping_list: ShoppingListCreate,
        user_id: UUID
    ) -> ShoppingList:
        """Create a new shopping list"""
        list_data = shopping_list.model_dump()
        list_data["household_id"] = str(list_data["household_id"])
        list_data["created_by"] = str(user_id)
        
        result = self.supabase.table("shopping_lists").insert(list_data).execute()
        return await self._enrich_list(result.data[0])
    
    async def update_shopping_list(
        self,
        list_id: UUID,
        list_update: ShoppingListUpdate
    ) -> Optional[ShoppingList]:
        """Update a shopping list"""
        update_data = list_update.model_dump(exclude_unset=True)
        
        result = self.supabase.table("shopping_lists")\
            .update(update_data)\
            .eq("id", str(list_id))\
            .execute()
        
        if not result.data:
            return None
        
        return await self._enrich_list(result.data[0])
    
    async def delete_shopping_list(self, list_id: UUID) -> bool:
        """Delete a shopping list and its items"""
        # Delete list items first
        self.supabase.table("shopping_list_items")\
            .delete()\
            .eq("list_id", str(list_id))\
            .execute()
        
        # Delete list
        result = self.supabase.table("shopping_lists")\
            .delete()\
            .eq("id", str(list_id))\
            .execute()
        
        return len(result.data) > 0
    
    # Shopping List Items
    async def add_list_item(
        self,
        list_id: UUID,
        item: ShoppingListItemCreate
    ) -> ShoppingListItem:
        """Add an item to a shopping list"""
        item_data = item.model_dump()
        item_data["list_id"] = str(list_id)
        
        result = self.supabase.table("shopping_list_items").insert(item_data).execute()
        return result.data[0]
    
    async def update_list_item(
        self,
        item_id: UUID,
        item_update: ShoppingListItemUpdate
    ) -> Optional[ShoppingListItem]:
        """Update a shopping list item"""
        update_data = item_update.model_dump(exclude_unset=True)
        
        result = self.supabase.table("shopping_list_items")\
            .update(update_data)\
            .eq("id", str(item_id))\
            .execute()
        
        if not result.data:
            return None
        
        return result.data[0]
    
    async def delete_list_item(self, item_id: UUID) -> bool:
        """Delete a shopping list item"""
        result = self.supabase.table("shopping_list_items")\
            .delete()\
            .eq("id", str(item_id))\
            .execute()
        
        return len(result.data) > 0
    
    async def toggle_item_checked(self, item_id: UUID) -> Optional[ShoppingListItem]:
        """Toggle the checked status of an item"""
        # Get current item
        result = self.supabase.table("shopping_list_items")\
            .select("checked")\
            .eq("id", str(item_id))\
            .execute()
        
        if not result.data:
            return None
        
        current_checked = result.data[0].get("checked", False)
        
        # Toggle
        update_result = self.supabase.table("shopping_list_items")\
            .update({"checked": not current_checked})\
            .eq("id", str(item_id))\
            .execute()
        
        return update_result.data[0] if update_result.data else None
    
    async def _enrich_list(self, list_data: dict) -> dict:
        """Add computed fields and items to list"""
        # Get list items
        items_result = self.supabase.table("shopping_list_items")\
            .select("*")\
            .eq("list_id", list_data["id"])\
            .order("created_at")\
            .execute()
        
        list_data["items"] = items_result.data
        list_data["total_items"] = len(items_result.data)
        list_data["checked_items"] = sum(1 for item in items_result.data if item.get("checked"))
        list_data["estimated_total"] = sum(
            item.get("estimated_price", 0) or 0 for item in items_result.data
        )
        
        return list_data
