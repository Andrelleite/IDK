export interface Item {
  id: string;
  household_id: string;
  name: string;
  barcode?: string;
  category?: string;
  quantity: number;
  unit: string;
  expiration_date?: string;
  purchase_date?: string;
  purchase_price?: number;
  store_name?: string;
  location: 'pantry' | 'fridge' | 'freezer';
  image_url?: string;
  notes?: string;
  created_at: string;
  updated_at: string;
  days_until_expiration?: number;
  is_low_stock: boolean;
}

export interface ItemCreate {
  household_id: string;
  name: string;
  barcode?: string;
  category?: string;
  quantity: number;
  unit?: string;
  expiration_date?: string;
  purchase_date?: string;
  purchase_price?: number;
  store_name?: string;
  location?: 'pantry' | 'fridge' | 'freezer';
  image_url?: string;
  notes?: string;
}

export interface ShoppingList {
  id: string;
  household_id: string;
  name: string;
  created_by: string;
  created_at: string;
  items: ShoppingListItem[];
  total_items: number;
  checked_items: number;
  estimated_total: number;
}

export interface ShoppingListItem {
  id: string;
  list_id: string;
  name: string;
  quantity: number;
  unit: string;
  checked: boolean;
  priority: 'low' | 'medium' | 'high';
  category?: string;
  estimated_price?: number;
  notes?: string;
  created_at: string;
}

export interface ShoppingListItemCreate {
  name: string;
  quantity: number;
  unit?: string;
  checked?: boolean;
  priority?: 'low' | 'medium' | 'high';
  category?: string;
  estimated_price?: number;
  notes?: string;
}

export interface Price {
  id: string;
  item_name: string;
  barcode?: string;
  price: number;
  unit?: string;
  store_id?: string;
  store_name?: string;
  recorded_at: string;
}

export interface PriceComparison {
  item_name: string;
  barcode?: string;
  stores: Array<{
    store_name: string;
    price: number;
    recorded_at: string;
  }>;
  best_deal?: {
    store_name: string;
    price: number;
    recorded_at: string;
  };
  potential_savings: number;
}

export interface DashboardSummary {
  total_items: number;
  expiring_soon: number;
  low_stock_items: number;
  active_shopping_lists: number;
  month_spending: number;
  alerts: {
    expiring: Item[];
    low_stock: Item[];
  };
}

export interface BarcodeProductInfo {
  barcode: string;
  name?: string;
  brand?: string;
  category?: string;
  image_url?: string;
  description?: string;
}
