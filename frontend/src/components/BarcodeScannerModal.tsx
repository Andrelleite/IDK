import { useState } from 'react';
import { X, Camera } from 'lucide-react';
import { barcodeAPI } from '@/services/barcode';
import { itemsAPI } from '@/services/items';
import type { BarcodeProductInfo, ItemCreate } from '@/types';
import toast from 'react-hot-toast';

interface BarcodeScannerModalProps {
  householdId: string;
  onClose: () => void;
  onSuccess: () => void;
}

export default function BarcodeScannerModal({ householdId, onClose, onSuccess }: BarcodeScannerModalProps) {
  const [barcode, setBarcode] = useState('');
  const [loading, setLoading] = useState(false);
  const [productInfo, setProductInfo] = useState<BarcodeProductInfo | null>(null);
  const [formData, setFormData] = useState<Partial<ItemCreate>>({
    household_id: householdId,
    quantity: 1,
    unit: 'piece',
    location: 'pantry',
  });

  const handleLookup = async () => {
    if (!barcode.trim()) {
      toast.error('Please enter a barcode');
      return;
    }

    try {
      setLoading(true);
      const info = await barcodeAPI.lookup(barcode);
      setProductInfo(info);
      
      // Pre-fill form with product info
      setFormData({
        ...formData,
        name: info.name || '',
        category: info.category || '',
        barcode: info.barcode,
        image_url: info.image_url,
      });
      
      toast.success('Product found!');
    } catch (error) {
      toast.error('Product not found. You can add it manually.');
      setProductInfo(null);
      setFormData({
        ...formData,
        barcode,
      });
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    
    if (!formData.name?.trim()) {
      toast.error('Please enter an item name');
      return;
    }

    try {
      await itemsAPI.create(formData as ItemCreate);
      toast.success('Item added successfully');
      onSuccess();
    } catch (error) {
      toast.error('Failed to add item');
      console.error(error);
    }
  };

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50 p-4">
      <div className="bg-white rounded-lg max-w-2xl w-full max-h-[90vh] overflow-y-auto">
        <div className="sticky top-0 bg-white border-b px-6 py-4 flex items-center justify-between">
          <h2 className="text-xl font-bold text-gray-900">Scan Barcode</h2>
          <button onClick={onClose} className="text-gray-400 hover:text-gray-600">
            <X className="h-6 w-6" />
          </button>
        </div>

        <div className="p-6 space-y-4">
          {/* Barcode Input */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Enter Barcode Number
            </label>
            <div className="flex gap-3">
              <input
                type="text"
                value={barcode}
                onChange={(e) => setBarcode(e.target.value)}
                onKeyPress={(e) => e.key === 'Enter' && handleLookup()}
                className="input flex-1"
                placeholder="e.g., 012345678905"
                autoFocus
              />
              <button
                onClick={handleLookup}
                disabled={loading}
                className="btn-primary"
              >
                {loading ? 'Looking up...' : 'Lookup'}
              </button>
            </div>
            <p className="text-sm text-gray-500 mt-2">
              <Camera className="inline h-4 w-4 mr-1" />
              Tip: Use a barcode scanner or type the number manually
            </p>
          </div>

          {/* Product Info Display */}
          {productInfo && (
            <div className="bg-green-50 border border-green-200 rounded-lg p-4">
              <h3 className="font-semibold text-green-900 mb-2">Product Found!</h3>
              {productInfo.image_url && (
                <img
                  src={productInfo.image_url}
                  alt={productInfo.name || 'Product'}
                  className="w-32 h-32 object-cover rounded mb-3"
                />
              )}
              <div className="space-y-1 text-sm">
                {productInfo.name && <p><strong>Name:</strong> {productInfo.name}</p>}
                {productInfo.brand && <p><strong>Brand:</strong> {productInfo.brand}</p>}
                {productInfo.category && <p><strong>Category:</strong> {productInfo.category}</p>}
              </div>
            </div>
          )}

          {/* Add Item Form */}
          {(productInfo || barcode) && (
            <form onSubmit={handleSubmit} className="space-y-4 pt-4 border-t">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Item Name *
                </label>
                <input
                  type="text"
                  value={formData.name}
                  onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                  className="input"
                  required
                />
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Quantity
                  </label>
                  <input
                    type="number"
                    min="0"
                    value={formData.quantity}
                    onChange={(e) => setFormData({ ...formData, quantity: parseInt(e.target.value) })}
                    className="input"
                  />
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-1">
                    Location
                  </label>
                  <select
                    value={formData.location}
                    onChange={(e) => setFormData({ ...formData, location: e.target.value as any })}
                    className="input"
                  >
                    <option value="pantry">Pantry</option>
                    <option value="fridge">Fridge</option>
                    <option value="freezer">Freezer</option>
                  </select>
                </div>
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Expiration Date
                </label>
                <input
                  type="date"
                  value={formData.expiration_date}
                  onChange={(e) => setFormData({ ...formData, expiration_date: e.target.value })}
                  className="input"
                />
              </div>

              <div className="flex gap-3 pt-4">
                <button type="submit" className="btn-primary flex-1">
                  Add to Inventory
                </button>
                <button type="button" onClick={onClose} className="btn-secondary">
                  Cancel
                </button>
              </div>
            </form>
          )}
        </div>
      </div>
    </div>
  );
}
