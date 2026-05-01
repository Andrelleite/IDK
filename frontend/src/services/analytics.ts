import api from './api';
import type { DashboardSummary } from '@/types';

export const analyticsAPI = {
  getDashboard: async (householdId: string) => {
    const { data } = await api.get('/api/analytics/dashboard', {
      params: { household_id: householdId },
    });
    return data as DashboardSummary;
  },

  getExpiringSoon: async (householdId: string, days: number = 7) => {
    const { data } = await api.get('/api/analytics/expiring-soon', {
      params: { household_id: householdId, days },
    });
    return data;
  },

  getLowStock: async (householdId: string, threshold: number = 2) => {
    const { data } = await api.get('/api/analytics/low-stock', {
      params: { household_id: householdId, threshold },
    });
    return data;
  },

  getSpending: async (householdId: string, startDate: string, endDate: string) => {
    const { data } = await api.get('/api/analytics/spending', {
      params: { household_id: householdId, start_date: startDate, end_date: endDate },
    });
    return data;
  },

  getWaste: async (householdId: string, days: number = 30) => {
    const { data } = await api.get('/api/analytics/waste', {
      params: { household_id: householdId, days },
    });
    return data;
  },
};

export default analyticsAPI;
