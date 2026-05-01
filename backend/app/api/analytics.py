from fastapi import APIRouter, Query
from typing import List
from uuid import UUID
from datetime import date

from app.services.supabase_client import get_supabase_client
from app.services.analytics_service import AnalyticsService

router = APIRouter()


@router.get("/expiring-soon")
async def get_expiring_soon(household_id: UUID, days: int = Query(7, ge=1, le=30)):
    """Get items expiring soon"""
    supabase = get_supabase_client()
    service = AnalyticsService(supabase)
    
    items = await service.get_expiring_soon(household_id, days)
    return {
        "items": items,
        "count": len(items),
        "days_threshold": days
    }


@router.get("/low-stock")
async def get_low_stock(household_id: UUID, threshold: int = Query(2, ge=0, le=10)):
    """Get low stock items"""
    supabase = get_supabase_client()
    service = AnalyticsService(supabase)
    
    items = await service.get_low_stock(household_id, threshold)
    return {
        "items": items,
        "count": len(items),
        "threshold": threshold
    }


@router.get("/spending")
async def get_spending_analytics(
    household_id: UUID,
    start_date: date,
    end_date: date,
    group_by: str = Query("day", regex="^(day|week|month|category|store)$")
):
    """Get spending analytics"""
    supabase = get_supabase_client()
    service = AnalyticsService(supabase)
    
    analytics = await service.get_spending_analytics(
        household_id, start_date, end_date, group_by
    )
    return analytics


@router.get("/waste")
async def get_waste_statistics(household_id: UUID, days: int = Query(30, ge=1, le=365)):
    """Get food waste statistics"""
    supabase = get_supabase_client()
    service = AnalyticsService(supabase)
    
    stats = await service.get_waste_statistics(household_id, days)
    return stats


@router.get("/usage-patterns")
async def get_usage_patterns(household_id: UUID, item_name: str = None):
    """Get usage patterns for items"""
    supabase = get_supabase_client()
    service = AnalyticsService(supabase)
    
    patterns = await service.get_usage_patterns(household_id, item_name)
    return patterns


@router.get("/dashboard")
async def get_dashboard_summary(household_id: UUID):
    """Get dashboard summary with key metrics"""
    supabase = get_supabase_client()
    service = AnalyticsService(supabase)
    
    summary = await service.get_dashboard_summary(household_id)
    return summary
