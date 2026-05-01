from typing import List, Optional
import aiohttp
from app.config import settings
from app.models.item import BarcodeProductInfo


class BarcodeService:
    """Service for barcode lookup"""
    
    async def lookup_barcode(self, barcode: str) -> Optional[BarcodeProductInfo]:
        """Look up product info from barcode using Open Food Facts API"""
        
        # Try Open Food Facts first
        product_info = await self._lookup_open_food_facts(barcode)
        
        if not product_info:
            # Could add other barcode APIs here as fallback
            pass
        
        return product_info
    
    async def _lookup_open_food_facts(self, barcode: str) -> Optional[BarcodeProductInfo]:
        """Look up product from Open Food Facts database"""
        url = f"{settings.OPEN_FOOD_FACTS_API}/product/{barcode}.json"
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url) as response:
                    if response.status == 200:
                        data = await response.json()
                        
                        if data.get("status") == 1 and data.get("product"):
                            product = data["product"]
                            
                            return BarcodeProductInfo(
                                barcode=barcode,
                                name=product.get("product_name") or product.get("product_name_en"),
                                brand=product.get("brands"),
                                category=self._extract_category(product.get("categories_tags", [])),
                                image_url=product.get("image_url"),
                                description=product.get("generic_name")
                            )
        except Exception as e:
            print(f"Error looking up barcode {barcode}: {e}")
            return None
        
        return None
    
    def _extract_category(self, categories_tags: List[str]) -> Optional[str]:
        """Extract a readable category from tags"""
        if not categories_tags:
            return None
        
        # Get the most specific category (last in list)
        category_tag = categories_tags[-1] if categories_tags else None
        
        if category_tag:
            # Remove "en:" prefix and format
            category = category_tag.replace("en:", "").replace("-", " ").title()
            return category
        
        return None
