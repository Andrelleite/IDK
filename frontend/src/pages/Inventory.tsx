import { useState, useEffect } from 'react';
import { Plus, Search, ScanBarcode, Filter } from 'lucide-react';
import { itemsAPI } from '@/services/items';
import type { Item } from '@/types';
import toast from 'react-hot-toast';
import ItemCard from '@/components/ItemCard';
import AddItemModal from '@/components/AddItemModal';
import BarcodeScannerModal from '@/components/BarcodeScannerModal';

const HOUSEHOLD_ID = '00000000-0000-0000-0000-000000000001';

export default function Inventory() {
  const [items, setItems] = useState<Item[]>([]);
  const [loading, setLoading] = useState(true);
  const [searchQuery, setSearchQuery] = useState('');
  const [showAddModal, setShowAddModal] = useState(false);
  const [showScannerModal, setShowScannerModal] = useState(false);
  const [filterLocation, setFilterLocation] = useState<string>('');
  const [filterCategory, setFilterCategory] = useState<string>('');

  useEffect(() => {
    loadItems();
  }, [filterLocation, filterCategory]);

  const loadItems = async () => {
    try {
      setLoading(true);
      const filters: any = {};
      if (filterLocation) filters.location = filterLocation;
      if (filterCategory) filters.category = filterCategory;
      
      const data = await itemsAPI.getAll(HOUSEHOLD_ID, filters);
      setItems(data);
    } catch (error) {
      toast.error('Failed to load items');
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  const handleDeleteItem = async (id: string) => {
    if (!confirm('Are you sure you want to delete this item?')) return;
    
    try {
      await itemsAPI.delete(id);
      setItems(items.filter(item => item.id !== id));
      toast.success('Item deleted');
    } catch (error) {
      toast.error('Failed to delete item');
    }
  };

  const filteredItems = items.filter(item =>
    item.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
    item.category?.toLowerCase().includes(searchQuery.toLowerCase())
  );

  return (
    <div>
      <div className="flex items-center justify-between mb-8">
        <h1 className="text-3xl font-bold text-gray-900">Inventory</h1>
        <div className="flex gap-3">
          <button
            onClick={() => setShowScannerModal(true)}
            className="btn-secondary flex items-center gap-2"
          >
            <ScanBarcode className="h-5 w-5" />
            Scan Barcode
          </button>
          <button
            onClick={() => setShowAddModal(true)}
            className="btn-primary flex items-center gap-2"
          >
            <Plus className="h-5 w-5" />
            Add Item
          </button>
        </div>
      </div>

      {/* Search and Filters */}
      <div className="card mb-6">
        <div className="flex flex-wrap gap-4">
          <div className="flex-1 min-w-[200px]">
            <div className="relative">
              <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 h-5 w-5 text-gray-400" />
              <input
                type="text"
                placeholder="Search items..."
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
                className="input pl-10"
              />
            </div>
          </div>
          <select
            value={filterLocation}
            onChange={(e) => setFilterLocation(e.target.value)}
            className="input w-48"
          >
            <option value="">All Locations</option>
            <option value="pantry">Pantry</option>
            <option value="fridge">Fridge</option>
            <option value="freezer">Freezer</option>
          </select>
          <select
            value={filterCategory}
            onChange={(e) => setFilterCategory(e.target.value)}
            className="input w-48"
          >
            <option value="">All Categories</option>
            <option value="Produce">Produce</option>
            <option value="Dairy">Dairy</option>
            <option value="Meat">Meat</option>
            <option value="Bakery">Bakery</option>
            <option value="Snacks">Snacks</option>
          </select>
        </div>
      </div>

      {/* Items Grid */}
      {loading ? (
        <div className="flex items-center justify-center h-64">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
        </div>
      ) : filteredItems.length > 0 ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
          {filteredItems.map((item) => (
            <ItemCard
              key={item.id}
              item={item}
              onDelete={handleDeleteItem}
              onUpdate={loadItems}
            />
          ))}
        </div>
      ) : (
        <div className="text-center py-12">
          <Package className="h-16 w-16 text-gray-400 mx-auto mb-4" />
          <h3 className="text-lg font-medium text-gray-900 mb-2">No items found</h3>
          <p className="text-gray-500 mb-4">Start by adding items to your inventory</p>
          <button onClick={() => setShowAddModal(true)} className="btn-primary">
            Add Your First Item
          </button>
        </div>
      )}

      {/* Modals */}
      {showAddModal && (
        <AddItemModal
          householdId={HOUSEHOLD_ID}
          onClose={() => setShowAddModal(false)}
          onSuccess={() => {
            setShowAddModal(false);
            loadItems();
          }}
        />
      )}

      {showScannerModal && (
        <BarcodeScannerModal
          householdId={HOUSEHOLD_ID}
          onClose={() => setShowScannerModal(false)}
          onSuccess={() => {
            setShowScannerModal(false);
            loadItems();
          }}
        />
      )}
    </div>
  );
}
