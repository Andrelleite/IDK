import { useState } from 'react';
import { Trash2, Plus, Check } from 'lucide-react';
import { shoppingListsAPI } from '@/services/shopping-lists';
import type { ShoppingList, ShoppingListItemCreate } from '@/types';
import toast from 'react-hot-toast';

interface ShoppingListCardProps {
  list: ShoppingList;
  onDelete: (id: string) => void;
  onUpdate: () => void;
}

export default function ShoppingListCard({ list, onDelete, onUpdate }: ShoppingListCardProps) {
  const [showAddItem, setShowAddItem] = useState(false);
  const [newItemName, setNewItemName] = useState('');

  const handleAddItem = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!newItemName.trim()) return;

    try {
      await shoppingListsAPI.addItem(list.id, { name: newItemName, quantity: 1 });
      setNewItemName('');
      setShowAddItem(false);
      onUpdate();
      toast.success('Item added');
    } catch (error) {
      toast.error('Failed to add item');
    }
  };

  const handleToggleItem = async (itemId: string) => {
    try {
      await shoppingListsAPI.toggleItem(list.id, itemId);
      onUpdate();
    } catch (error) {
      toast.error('Failed to update item');
    }
  };

  const handleDeleteItem = async (itemId: string) => {
    try {
      await shoppingListsAPI.deleteItem(list.id, itemId);
      onUpdate();
      toast.success('Item removed');
    } catch (error) {
      toast.error('Failed to remove item');
    }
  };

  const progress = list.total_items > 0 
    ? Math.round((list.checked_items / list.total_items) * 100) 
    : 0;

  return (
    <div className="card">
      <div className="flex items-start justify-between mb-4">
        <div className="flex-1">
          <h3 className="font-semibold text-gray-900 text-lg mb-1">{list.name}</h3>
          <p className="text-sm text-gray-600">
            {list.checked_items} of {list.total_items} items checked
          </p>
        </div>
        <button
          onClick={() => onDelete(list.id)}
          className="text-gray-400 hover:text-red-600 transition-colors"
        >
          <Trash2 className="h-5 w-5" />
        </button>
      </div>

      {/* Progress Bar */}
      <div className="mb-4">
        <div className="w-full bg-gray-200 rounded-full h-2">
          <div
            className="bg-primary-600 h-2 rounded-full transition-all"
            style={{ width: `${progress}%` }}
          />
        </div>
      </div>

      {/* Items List */}
      <div className="space-y-2 mb-4">
        {list.items.map((item) => (
          <div
            key={item.id}
            className="flex items-center gap-3 p-2 rounded hover:bg-gray-50"
          >
            <button
              onClick={() => handleToggleItem(item.id)}
              className={`flex-shrink-0 w-5 h-5 rounded border-2 flex items-center justify-center transition-colors ${
                item.checked
                  ? 'bg-primary-600 border-primary-600'
                  : 'border-gray-300 hover:border-primary-400'
              }`}
            >
              {item.checked && <Check className="h-3 w-3 text-white" />}
            </button>
            <span className={`flex-1 ${item.checked ? 'line-through text-gray-400' : 'text-gray-700'}`}>
              {item.name} ({item.quantity} {item.unit})
            </span>
            <button
              onClick={() => handleDeleteItem(item.id)}
              className="text-gray-400 hover:text-red-600 transition-colors"
            >
              <Trash2 className="h-4 w-4" />
            </button>
          </div>
        ))}
      </div>

      {/* Add Item */}
      {showAddItem ? (
        <form onSubmit={handleAddItem} className="flex gap-2">
          <input
            type="text"
            value={newItemName}
            onChange={(e) => setNewItemName(e.target.value)}
            placeholder="Item name"
            className="input flex-1 text-sm"
            autoFocus
          />
          <button type="submit" className="btn-primary text-sm px-3">
            Add
          </button>
          <button
            type="button"
            onClick={() => {
              setShowAddItem(false);
              setNewItemName('');
            }}
            className="btn-secondary text-sm px-3"
          >
            Cancel
          </button>
        </form>
      ) : (
        <button
          onClick={() => setShowAddItem(true)}
          className="w-full py-2 border-2 border-dashed border-gray-300 rounded-lg text-gray-600 hover:border-primary-400 hover:text-primary-600 transition-colors flex items-center justify-center gap-2"
        >
          <Plus className="h-4 w-4" />
          Add Item
        </button>
      )}

      {/* Estimated Total */}
      {list.estimated_total > 0 && (
        <div className="mt-4 pt-4 border-t">
          <div className="flex justify-between items-center text-sm">
            <span className="text-gray-600">Estimated Total:</span>
            <span className="font-semibold text-gray-900">
              ${list.estimated_total.toFixed(2)}
            </span>
          </div>
        </div>
      )}
    </div>
  );
}
