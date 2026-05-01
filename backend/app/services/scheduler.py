from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime, timedelta
import logging

from app.services.supabase_client import get_supabase_client

logger = logging.getLogger(__name__)

scheduler = BackgroundScheduler()


def check_expiring_items():
    """Check for expiring items and send notifications"""
    logger.info("Checking for expiring items...")
    
    try:
        supabase = get_supabase_client()
        
        # Get items expiring in 3 days
        threshold_date = (datetime.now() + timedelta(days=3)).date().isoformat()
        
        result = supabase.table("items")\
            .select("*, households!inner(id, name)")\
            .lte("expiration_date", threshold_date)\
            .gte("expiration_date", datetime.now().date().isoformat())\
            .execute()
        
        expiring_items = result.data
        
        if expiring_items:
            logger.info(f"Found {len(expiring_items)} items expiring soon")
            # Here you would send notifications (email, push, etc.)
            # For now, just log
            for item in expiring_items:
                logger.info(f"Item expiring: {item['name']} on {item['expiration_date']}")
        
    except Exception as e:
        logger.error(f"Error checking expiring items: {e}")


def check_low_stock():
    """Check for low stock items"""
    logger.info("Checking for low stock items...")
    
    try:
        supabase = get_supabase_client()
        
        result = supabase.table("items")\
            .select("*, households!inner(id, name)")\
            .lte("quantity", 2)\
            .gt("quantity", 0)\
            .execute()
        
        low_stock_items = result.data
        
        if low_stock_items:
            logger.info(f"Found {len(low_stock_items)} low stock items")
            # Send notifications
        
    except Exception as e:
        logger.error(f"Error checking low stock: {e}")


def start_scheduler():
    """Start the background scheduler"""
    logger.info("Starting background scheduler...")
    
    # Check expiring items every day at 9 AM
    scheduler.add_job(
        check_expiring_items,
        'cron',
        hour=9,
        minute=0,
        id='check_expiring_items'
    )
    
    # Check low stock every day at 9 AM
    scheduler.add_job(
        check_low_stock,
        'cron',
        hour=9,
        minute=0,
        id='check_low_stock'
    )
    
    scheduler.start()
    logger.info("Scheduler started successfully")


def stop_scheduler():
    """Stop the background scheduler"""
    logger.info("Stopping background scheduler...")
    scheduler.shutdown()
    logger.info("Scheduler stopped")
