import api from './api';
import type { ShoppingList, ShoppingListItem, ShoppingListItemCreate } from '@/types';

export const shoppingListsAPI = {
  getAll: async (householdId: string) => {
    const { data } = await api.get('/api/lists', {
      params: { household_id: householdId },
    });
    return data as ShoppingList[];
  },

  getById: async (id: string) => {
    const { data } = await api.get(`/api/lists/${id}`);
    return data as ShoppingList;
  },

  create: async (name: string, householdId: string, userId: string) => {
    const { data } = await api.post('/api/lists', 
      { name, household_id: householdId },
      { params: { user_id: userId } }
    );
    return data as ShoppingList;
  },

  update: async (id: string, updates: { name?: string }) => {
    const { data } = await api.put(`/api/lists/${id}`, updates);
    return data as ShoppingList;
  },

  delete: async (id: string) => {
    await api.delete(`/api/lists/${id}`);
  },

  // List items
  addItem: async (listId: string, item: ShoppingListItemCreate) => {
    const { data } = await api.post(`/api/lists/${listId}/items`, item);
    return data as ShoppingListItem;
  },

  updateItem: async (listId: string, itemId: string, updates: Partial<ShoppingListItemCreate>) => {
    const { data } = await api.put(`/api/lists/${listId}/items/${itemId}`, updates);
    return data as ShoppingListItem;
  },

  deleteItem: async (listId: string, itemId: string) => {
    await api.delete(`/api/lists/${listId}/items/${itemId}`);
  },

  toggleItem: async (listId: string, itemId: string) => {
    const { data } = await api.post(`/api/lists/${listId}/items/${itemId}/toggle`);
    return data as ShoppingListItem;
  },
};

export default shoppingListsAPI;
