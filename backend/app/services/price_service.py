from typing import List, Optional
from uuid import UUID
from datetime import datetime, timedelta
from supabase import Client

from app.models.price import Price, PriceCreate, PriceHistory, PriceComparison


class PriceService:
    """Service for price tracking and comparison"""
    
    def __init__(self, supabase: Client):
        self.supabase = supabase
    
    async def get_prices(
        self,
        item_name: Optional[str] = None,
        barcode: Optional[str] = None,
        store_id: Optional[UUID] = None,
        days: int = 30
    ) -> List[Price]:
        """Get price history with filters"""
        cutoff_date = (datetime.utcnow() - timedelta(days=days)).isoformat()
        
        query = self.supabase.table("price_history")\
            .select("*")\
            .gte("recorded_at", cutoff_date)
        
        if item_name:
            query = query.eq("item_name", item_name)
        if barcode:
            query = query.eq("barcode", barcode)
        if store_id:
            query = query.eq("store_id", str(store_id))
        
        query = query.order("recorded_at", desc=True)
        
        result = query.execute()
        return result.data
    
    async def record_price(self, price: PriceCreate) -> Price:
        """Record a new price"""
        price_data = price.model_dump()
        if price_data.get("store_id"):
            price_data["store_id"] = str(price_data["store_id"])
        
        price_data["recorded_at"] = datetime.utcnow().isoformat()
        
        result = self.supabase.table("price_history").insert(price_data).execute()
        return result.data[0]
    
    async def get_price_history(self, item_name: str, days: int = 30) -> Optional[PriceHistory]:
        """Get price history for a specific item"""
        prices = await self.get_prices(item_name=item_name, days=days)
        
        if not prices:
            return None
        
        price_values = [p["price"] for p in prices]
        
        # Find best store (lowest average price)
        store_prices = {}
        for p in prices:
            store = p.get("store_name", "Unknown")
            if store not in store_prices:
                store_prices[store] = []
            store_prices[store].append(p["price"])
        
        best_store = min(
            store_prices.items(),
            key=lambda x: sum(x[1]) / len(x[1])
        )[0] if store_prices else None
        
        return {
            "item_name": item_name,
            "barcode": prices[0].get("barcode"),
            "prices": prices,
            "lowest_price": min(price_values),
            "highest_price": max(price_values),
            "average_price": sum(price_values) / len(price_values),
            "best_store": best_store
        }
    
    async def compare_prices(
        self,
        item_name: str,
        barcode: Optional[str] = None
    ) -> Optional[PriceComparison]:
        """Compare prices across stores"""
        # Get recent prices (last 7 days)
        prices = await self.get_prices(item_name=item_name, barcode=barcode, days=7)
        
        if not prices:
            return None
        
        # Group by store and get latest price
        store_prices = {}
        for p in prices:
            store = p.get("store_name", "Unknown")
            if store not in store_prices or p["recorded_at"] > store_prices[store]["recorded_at"]:
                store_prices[store] = {
                    "store_name": store,
                    "price": p["price"],
                    "recorded_at": p["recorded_at"]
                }
        
        stores_list = list(store_prices.values())
        
        if not stores_list:
            return None
        
        # Find best deal
        best_deal = min(stores_list, key=lambda x: x["price"])
        worst_price = max(s["price"] for s in stores_list)
        potential_savings = worst_price - best_deal["price"]
        
        return {
            "item_name": item_name,
            "barcode": barcode,
            "stores": stores_list,
            "best_deal": best_deal,
            "potential_savings": round(potential_savings, 2)
        }
    
    async def get_best_deals(self, household_id: UUID, limit: int = 10) -> List[dict]:
        """Get best deals based on price drops"""
        # This is a simplified version - in production you'd want more sophisticated logic
        
        # Get items from household
        items_result = self.supabase.table("items")\
            .select("name, barcode")\
            .eq("household_id", str(household_id))\
            .execute()
        
        deals = []
        for item in items_result.data:
            comparison = await self.compare_prices(item["name"], item.get("barcode"))
            if comparison and comparison["potential_savings"] > 0:
                deals.append({
                    "item_name": item["name"],
                    "best_store": comparison["best_deal"]["store_name"],
                    "best_price": comparison["best_deal"]["price"],
                    "savings": comparison["potential_savings"]
                })
        
        # Sort by savings
        deals.sort(key=lambda x: x["savings"], reverse=True)
        return deals[:limit]
