import api from './api';
import type { BarcodeProductInfo } from '@/types';

export const barcodeAPI = {
  lookup: async (barcode: string) => {
    const { data } = await api.get(`/api/barcode/lookup/${barcode}`);
    return data as BarcodeProductInfo;
  },

  scan: async (barcode: string, householdId: string) => {
    const { data } = await api.post('/api/barcode/scan', null, {
      params: { barcode, household_id: householdId },
    });
    return data;
  },
};

export default barcodeAPI;
