import { useState, useEffect } from 'react';
import { Plus, ChevronRight } from 'lucide-react';
import { shoppingListsAPI } from '@/services/shopping-lists';
import type { ShoppingList } from '@/types';
import toast from 'react-hot-toast';
import ShoppingListCard from '@/components/ShoppingListCard';

const HOUSEHOLD_ID = '00000000-0000-0000-0000-000000000001';
const USER_ID = '00000000-0000-0000-0000-000000000002';

export default function ShoppingLists() {
  const [lists, setLists] = useState<ShoppingList[]>([]);
  const [loading, setLoading] = useState(true);
  const [newListName, setNewListName] = useState('');
  const [showNewListForm, setShowNewListForm] = useState(false);

  useEffect(() => {
    loadLists();
  }, []);

  const loadLists = async () => {
    try {
      setLoading(true);
      const data = await shoppingListsAPI.getAll(HOUSEHOLD_ID);
      setLists(data);
    } catch (error) {
      toast.error('Failed to load shopping lists');
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  const handleCreateList = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!newListName.trim()) return;

    try {
      await shoppingListsAPI.create(newListName, HOUSEHOLD_ID, USER_ID);
      setNewListName('');
      setShowNewListForm(false);
      loadLists();
      toast.success('Shopping list created');
    } catch (error) {
      toast.error('Failed to create list');
    }
  };

  const handleDeleteList = async (id: string) => {
    if (!confirm('Delete this shopping list?')) return;

    try {
      await shoppingListsAPI.delete(id);
      setLists(lists.filter(list => list.id !== id));
      toast.success('List deleted');
    } catch (error) {
      toast.error('Failed to delete list');
    }
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-96">
        <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600"></div>
      </div>
    );
  }

  return (
    <div>
      <div className="flex items-center justify-between mb-8">
        <h1 className="text-3xl font-bold text-gray-900">Shopping Lists</h1>
        <button
          onClick={() => setShowNewListForm(true)}
          className="btn-primary flex items-center gap-2"
        >
          <Plus className="h-5 w-5" />
          New List
        </button>
      </div>

      {/* New List Form */}
      {showNewListForm && (
        <div className="card mb-6">
          <form onSubmit={handleCreateList} className="flex gap-3">
            <input
              type="text"
              placeholder="List name (e.g., Weekly Groceries)"
              value={newListName}
              onChange={(e) => setNewListName(e.target.value)}
              className="input flex-1"
              autoFocus
            />
            <button type="submit" className="btn-primary">
              Create
            </button>
            <button
              type="button"
              onClick={() => {
                setShowNewListForm(false);
                setNewListName('');
              }}
              className="btn-secondary"
            >
              Cancel
            </button>
          </form>
        </div>
      )}

      {/* Lists Grid */}
      {lists.length > 0 ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {lists.map((list) => (
            <ShoppingListCard
              key={list.id}
              list={list}
              onDelete={handleDeleteList}
              onUpdate={loadLists}
            />
          ))}
        </div>
      ) : (
        <div className="text-center py-12">
          <ShoppingCart className="h-16 w-16 text-gray-400 mx-auto mb-4" />
          <h3 className="text-lg font-medium text-gray-900 mb-2">No shopping lists yet</h3>
          <p className="text-gray-500 mb-4">Create your first list to get started</p>
          <button onClick={() => setShowNewListForm(true)} className="btn-primary">
            Create Shopping List
          </button>
        </div>
      )}
    </div>
  );
}
