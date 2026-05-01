import api from './api';
import type { Item, ItemCreate } from '@/types';

export const itemsAPI = {
  getAll: async (householdId: string, filters?: Record<string, any>) => {
    const { data } = await api.get('/api/items', {
      params: { household_id: householdId, ...filters },
    });
    return data as Item[];
  },

  getById: async (id: string) => {
    const { data } = await api.get(`/api/items/${id}`);
    return data as Item;
  },

  create: async (item: ItemCreate) => {
    const { data } = await api.post('/api/items', item);
    return data as Item;
  },

  update: async (id: string, updates: Partial<ItemCreate>) => {
    const { data } = await api.put(`/api/items/${id}`, updates);
    return data as Item;
  },

  delete: async (id: string) => {
    await api.delete(`/api/items/${id}`);
  },

  consume: async (id: string, quantity: number = 1) => {
    const { data } = await api.post(`/api/items/${id}/consume`, null, {
      params: { quantity },
    });
    return data as Item;
  },

  getCategories: async (householdId: string) => {
    const { data } = await api.get('/api/items/categories/list', {
      params: { household_id: householdId },
    });
    return data.categories as string[];
  },
};

export default itemsAPI;
