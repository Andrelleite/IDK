from typing import List, Dict
from uuid import UUID
from datetime import date, datetime, timedelta
from supabase import Client


class AnalyticsService:
    """Service for analytics and insights"""
    
    def __init__(self, supabase: Client):
        self.supabase = supabase
    
    async def get_expiring_soon(self, household_id: UUID, days: int = 7) -> List[dict]:
        """Get items expiring within specified days"""
        threshold_date = (date.today() + timedelta(days=days)).isoformat()
        
        result = self.supabase.table("items")\
            .select("*")\
            .eq("household_id", str(household_id))\
            .lte("expiration_date", threshold_date)\
            .gte("expiration_date", date.today().isoformat())\
            .order("expiration_date")\
            .execute()
        
        return result.data
    
    async def get_low_stock(self, household_id: UUID, threshold: int = 2) -> List[dict]:
        """Get items with low stock"""
        result = self.supabase.table("items")\
            .select("*")\
            .eq("household_id", str(household_id))\
            .lte("quantity", threshold)\
            .gt("quantity", 0)\
            .order("quantity")\
            .execute()
        
        return result.data
    
    async def get_spending_analytics(
        self,
        household_id: UUID,
        start_date: date,
        end_date: date,
        group_by: str = "day"
    ) -> Dict:
        """Get spending analytics"""
        result = self.supabase.table("items")\
            .select("purchase_date, purchase_price, category, store_name")\
            .eq("household_id", str(household_id))\
            .gte("purchase_date", start_date.isoformat())\
            .lte("purchase_date", end_date.isoformat())\
            .not_.is_("purchase_price", "null")\
            .execute()
        
        items = result.data
        
        if not items:
            return {
                "total_spent": 0,
                "average_per_item": 0,
                "by_category": {},
                "by_store": {},
                "timeline": []
            }
        
        # Calculate totals
        total_spent = sum(item["purchase_price"] for item in items)
        average = total_spent / len(items) if items else 0
        
        # Group by category
        by_category = {}
        for item in items:
            cat = item.get("category", "Uncategorized")
            if cat not in by_category:
                by_category[cat] = {"count": 0, "total": 0}
            by_category[cat]["count"] += 1
            by_category[cat]["total"] += item["purchase_price"]
        
        # Group by store
        by_store = {}
        for item in items:
            store = item.get("store_name", "Unknown")
            if store not in by_store:
                by_store[store] = {"count": 0, "total": 0}
            by_store[store]["count"] += 1
            by_store[store]["total"] += item["purchase_price"]
        
        return {
            "total_spent": round(total_spent, 2),
            "average_per_item": round(average, 2),
            "total_items": len(items),
            "by_category": by_category,
            "by_store": by_store,
            "date_range": {
                "start": start_date.isoformat(),
                "end": end_date.isoformat()
            }
        }
    
    async def get_waste_statistics(self, household_id: UUID, days: int = 30) -> Dict:
        """Get food waste statistics"""
        # Items that expired and were likely wasted
        start_date = (date.today() - timedelta(days=days)).isoformat()
        
        # Get items that expired in the time period
        result = self.supabase.table("items")\
            .select("*")\
            .eq("household_id", str(household_id))\
            .lt("expiration_date", date.today().isoformat())\
            .gte("expiration_date", start_date)\
            .execute()
        
        expired_items = result.data
        
        # Calculate waste metrics
        total_items_wasted = len(expired_items)
        estimated_value_wasted = sum(
            item.get("purchase_price", 0) or 0 for item in expired_items
        )
        
        # Group by category
        by_category = {}
        for item in expired_items:
            cat = item.get("category", "Uncategorized")
            if cat not in by_category:
                by_category[cat] = {"count": 0, "value": 0}
            by_category[cat]["count"] += 1
            by_category[cat]["value"] += item.get("purchase_price", 0) or 0
        
        return {
            "total_items_wasted": total_items_wasted,
            "estimated_value_wasted": round(estimated_value_wasted, 2),
            "by_category": by_category,
            "period_days": days
        }
    
    async def get_usage_patterns(
        self,
        household_id: UUID,
        item_name: Optional[str] = None
    ) -> Dict:
        """Get usage patterns from logs"""
        query = self.supabase.table("usage_logs")\
            .select("*, items!inner(household_id, name)")\
            .eq("items.household_id", str(household_id))
        
        if item_name:
            query = query.eq("items.name", item_name)
        
        result = query.execute()
        
        logs = result.data
        
        if not logs:
            return {"patterns": [], "total_usage": 0}
        
        total_usage = sum(log["quantity_used"] for log in logs)
        
        return {
            "total_usage": total_usage,
            "usage_count": len(logs),
            "average_per_use": round(total_usage / len(logs), 2) if logs else 0
        }
    
    async def get_dashboard_summary(self, household_id: UUID) -> Dict:
        """Get dashboard summary with key metrics"""
        # Get various metrics
        expiring_soon = await self.get_expiring_soon(household_id, days=7)
        low_stock = await self.get_low_stock(household_id)
        
        # Get total items
        items_result = self.supabase.table("items")\
            .select("id", count="exact")\
            .eq("household_id", str(household_id))\
            .execute()
        
        total_items = items_result.count if hasattr(items_result, 'count') else len(items_result.data)
        
        # Get shopping lists
        lists_result = self.supabase.table("shopping_lists")\
            .select("id", count="exact")\
            .eq("household_id", str(household_id))\
            .execute()
        
        active_lists = lists_result.count if hasattr(lists_result, 'count') else len(lists_result.data)
        
        # Get spending for current month
        start_of_month = date.today().replace(day=1)
        spending = await self.get_spending_analytics(
            household_id,
            start_of_month,
            date.today()
        )
        
        return {
            "total_items": total_items,
            "expiring_soon": len(expiring_soon),
            "low_stock_items": len(low_stock),
            "active_shopping_lists": active_lists,
            "month_spending": spending["total_spent"],
            "alerts": {
                "expiring": expiring_soon[:5],  # Top 5
                "low_stock": low_stock[:5]
            }
        }
