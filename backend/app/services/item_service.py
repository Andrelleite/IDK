from typing import List, Optional
from uuid import UUID
from datetime import date, datetime, timedelta
from supabase import Client

from app.models.item import Item, ItemCreate, ItemUpdate


class ItemService:
    """Service for managing inventory items"""
    
    def __init__(self, supabase: Client):
        self.supabase = supabase
    
    async def get_items(
        self,
        household_id: UUID,
        category: Optional[str] = None,
        location: Optional[str] = None,
        expiring_soon: Optional[bool] = None,
        low_stock: Optional[bool] = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[Item]:
        """Get items with filters"""
        query = self.supabase.table("items").select("*")
        query = query.eq("household_id", str(household_id))
        
        if category:
            query = query.eq("category", category)
        if location:
            query = query.eq("location", location)
        if low_stock:
            query = query.lte("quantity", 2)
        
        query = query.range(skip, skip + limit - 1)
        query = query.order("created_at", desc=True)
        
        result = query.execute()
        items = [self._enrich_item(item) for item in result.data]
        
        # Filter expiring soon in Python (Supabase doesn't support date math easily)
        if expiring_soon:
            threshold = date.today() + timedelta(days=7)
            items = [
                item for item in items
                if item.get("expiration_date") and 
                datetime.fromisoformat(item["expiration_date"]).date() <= threshold
            ]
        
        return items
    
    async def get_item(self, item_id: UUID) -> Optional[Item]:
        """Get a single item by ID"""
        result = self.supabase.table("items").select("*").eq("id", str(item_id)).execute()
        
        if not result.data:
            return None
        
        return self._enrich_item(result.data[0])
    
    async def create_item(self, item: ItemCreate) -> Item:
        """Create a new item"""
        item_data = item.model_dump()
        item_data["household_id"] = str(item_data["household_id"])
        
        # Convert dates to ISO format
        if item_data.get("expiration_date"):
            item_data["expiration_date"] = item_data["expiration_date"].isoformat()
        if item_data.get("purchase_date"):
            item_data["purchase_date"] = item_data["purchase_date"].isoformat()
        
        result = self.supabase.table("items").insert(item_data).execute()
        return self._enrich_item(result.data[0])
    
    async def update_item(self, item_id: UUID, item_update: ItemUpdate) -> Optional[Item]:
        """Update an item"""
        update_data = item_update.model_dump(exclude_unset=True)
        
        # Convert dates to ISO format
        if update_data.get("expiration_date"):
            update_data["expiration_date"] = update_data["expiration_date"].isoformat()
        if update_data.get("purchase_date"):
            update_data["purchase_date"] = update_data["purchase_date"].isoformat()
        
        update_data["updated_at"] = datetime.utcnow().isoformat()
        
        result = self.supabase.table("items").update(update_data).eq("id", str(item_id)).execute()
        
        if not result.data:
            return None
        
        return self._enrich_item(result.data[0])
    
    async def delete_item(self, item_id: UUID) -> bool:
        """Delete an item"""
        result = self.supabase.table("items").delete().eq("id", str(item_id)).execute()
        return len(result.data) > 0
    
    async def consume_item(self, item_id: UUID, quantity: int) -> Optional[Item]:
        """Reduce item quantity (mark as consumed)"""
        # Get current item
        item = await self.get_item(item_id)
        if not item:
            return None
        
        new_quantity = max(0, item["quantity"] - quantity)
        
        # Update quantity
        result = self.supabase.table("items").update({
            "quantity": new_quantity,
            "updated_at": datetime.utcnow().isoformat()
        }).eq("id", str(item_id)).execute()
        
        # Log usage
        if result.data:
            self.supabase.table("usage_logs").insert({
                "item_id": str(item_id),
                "quantity_used": quantity,
                "used_at": datetime.utcnow().isoformat()
            }).execute()
        
        return self._enrich_item(result.data[0]) if result.data else None
    
    async def get_categories(self, household_id: UUID) -> List[str]:
        """Get all unique categories for a household"""
        result = self.supabase.table("items")\
            .select("category")\
            .eq("household_id", str(household_id))\
            .execute()
        
        categories = set(item["category"] for item in result.data if item.get("category"))
        return sorted(list(categories))
    
    def _enrich_item(self, item_data: dict) -> dict:
        """Add computed fields to item"""
        # Calculate days until expiration
        if item_data.get("expiration_date"):
            exp_date = datetime.fromisoformat(item_data["expiration_date"]).date()
            today = date.today()
            item_data["days_until_expiration"] = (exp_date - today).days
        
        # Check if low stock
        item_data["is_low_stock"] = item_data.get("quantity", 0) <= 2
        
        return item_data
