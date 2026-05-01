import { useState, useEffect } from 'react';
import { analyticsAPI } from '@/services/analytics';
import toast from 'react-hot-toast';

const HOUSEHOLD_ID = '00000000-0000-0000-0000-000000000001';

export default function Analytics() {
  const [loading, setLoading] = useState(true);
  const [wasteStats, setWasteStats] = useState<any>(null);
  const [spending, setSpending] = useState<any>(null);

  useEffect(() => {
    loadAnalytics();
  }, []);

  const loadAnalytics = async () => {
    try {
      setLoading(true);
      
      // Get waste stats
      const waste = await analyticsAPI.getWaste(HOUSEHOLD_ID, 30);
      setWasteStats(waste);

      // Get spending for current month
      const now = new Date();
      const startOfMonth = new Date(now.getFullYear(), now.getMonth(), 1);
      const spendingData = await analyticsAPI.getSpending(
        HOUSEHOLD_ID,
        startOfMonth.toISOString().split('T')[0],
        now.toISOString().split('T')[0]
      );
      setSpending(spendingData);
    } catch (error) {
      toast.error('Failed to load analytics');
      console.error(error);
    } finally {
      setLoading(false);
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
      <h1 className="text-3xl font-bold text-gray-900 mb-8">Analytics</h1>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Spending Analytics */}
        <div className="card">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Monthly Spending</h2>
          <div className="space-y-4">
            <div className="flex justify-between items-center">
              <span className="text-gray-600">Total Spent</span>
              <span className="text-2xl font-bold text-gray-900">
                ${spending?.total_spent?.toFixed(2) || '0.00'}
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-gray-600">Total Items</span>
              <span className="text-lg font-medium text-gray-900">
                {spending?.total_items || 0}
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-gray-600">Average per Item</span>
              <span className="text-lg font-medium text-gray-900">
                ${spending?.average_per_item?.toFixed(2) || '0.00'}
              </span>
            </div>
          </div>

          {spending?.by_category && Object.keys(spending.by_category).length > 0 && (
            <>
              <h3 className="text-lg font-semibold text-gray-900 mt-6 mb-3">By Category</h3>
              <div className="space-y-2">
                {Object.entries(spending.by_category).map(([category, data]: [string, any]) => (
                  <div key={category} className="flex justify-between items-center p-2 bg-gray-50 rounded">
                    <span className="text-gray-700">{category}</span>
                    <span className="font-medium text-gray-900">${data.total.toFixed(2)}</span>
                  </div>
                ))}
              </div>
            </>
          )}
        </div>

        {/* Waste Statistics */}
        <div className="card">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Food Waste (Last 30 Days)</h2>
          <div className="space-y-4">
            <div className="flex justify-between items-center">
              <span className="text-gray-600">Items Wasted</span>
              <span className="text-2xl font-bold text-red-600">
                {wasteStats?.total_items_wasted || 0}
              </span>
            </div>
            <div className="flex justify-between items-center">
              <span className="text-gray-600">Estimated Value Lost</span>
              <span className="text-lg font-medium text-red-600">
                ${wasteStats?.estimated_value_wasted?.toFixed(2) || '0.00'}
              </span>
            </div>
          </div>

          {wasteStats?.by_category && Object.keys(wasteStats.by_category).length > 0 && (
            <>
              <h3 className="text-lg font-semibold text-gray-900 mt-6 mb-3">By Category</h3>
              <div className="space-y-2">
                {Object.entries(wasteStats.by_category).map(([category, data]: [string, any]) => (
                  <div key={category} className="flex justify-between items-center p-2 bg-red-50 rounded">
                    <span className="text-gray-700">{category}</span>
                    <div className="text-right">
                      <span className="font-medium text-gray-900">{data.count} items</span>
                      <span className="text-sm text-gray-600 ml-2">${data.value.toFixed(2)}</span>
                    </div>
                  </div>
                ))}
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
