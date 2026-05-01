import { useState, useEffect } from 'react';
import { AlertCircle, Package, ShoppingCart, TrendingDown, DollarSign } from 'lucide-react';
import { analyticsAPI } from '@/services/analytics';
import type { DashboardSummary } from '@/types';
import toast from 'react-hot-toast';

// Mock household ID - in production, this would come from auth context
const HOUSEHOLD_ID = '00000000-0000-0000-0000-000000000001';

export default function Dashboard() {
  const [summary, setSummary] = useState<DashboardSummary | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadDashboard();
  }, []);

  const loadDashboard = async () => {
    try {
      setLoading(true);
      const data = await analyticsAPI.getDashboard(HOUSEHOLD_ID);
      setSummary(data);
    } catch (error) {
      toast.error('Failed to load dashboard');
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

  const stats = [
    {
      name: 'Total Items',
      value: summary?.total_items || 0,
      icon: Package,
      color: 'bg-blue-500',
    },
    {
      name: 'Expiring Soon',
      value: summary?.expiring_soon || 0,
      icon: AlertCircle,
      color: 'bg-orange-500',
    },
    {
      name: 'Low Stock',
      value: summary?.low_stock_items || 0,
      icon: TrendingDown,
      color: 'bg-red-500',
    },
    {
      name: 'Active Lists',
      value: summary?.active_shopping_lists || 0,
      icon: ShoppingCart,
      color: 'bg-green-500',
    },
    {
      name: 'Month Spending',
      value: `$${summary?.month_spending?.toFixed(2) || '0.00'}`,
      icon: DollarSign,
      color: 'bg-purple-500',
    },
  ];

  return (
    <div>
      <h1 className="text-3xl font-bold text-gray-900 mb-8">Dashboard</h1>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-6 mb-8">
        {stats.map((stat) => {
          const Icon = stat.icon;
          return (
            <div key={stat.name} className="card">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm text-gray-600 mb-1">{stat.name}</p>
                  <p className="text-2xl font-bold text-gray-900">{stat.value}</p>
                </div>
                <div className={`${stat.color} p-3 rounded-lg`}>
                  <Icon className="h-6 w-6 text-white" />
                </div>
              </div>
            </div>
          );
        })}
      </div>

      {/* Alerts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Expiring Soon */}
        <div className="card">
          <h2 className="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
            <AlertCircle className="h-5 w-5 text-orange-500" />
            Items Expiring Soon
          </h2>
          {summary?.alerts.expiring && summary.alerts.expiring.length > 0 ? (
            <div className="space-y-3">
              {summary.alerts.expiring.map((item) => (
                <div key={item.id} className="flex items-center justify-between p-3 bg-orange-50 rounded-lg">
                  <div>
                    <p className="font-medium text-gray-900">{item.name}</p>
                    <p className="text-sm text-gray-600">
                      {item.days_until_expiration !== undefined && 
                        `${item.days_until_expiration} days remaining`}
                    </p>
                  </div>
                  <span className="text-sm text-orange-600 font-medium">
                    {item.quantity} {item.unit}
                  </span>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-gray-500 text-center py-4">No items expiring soon</p>
          )}
        </div>

        {/* Low Stock */}
        <div className="card">
          <h2 className="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
            <TrendingDown className="h-5 w-5 text-red-500" />
            Low Stock Items
          </h2>
          {summary?.alerts.low_stock && summary.alerts.low_stock.length > 0 ? (
            <div className="space-y-3">
              {summary.alerts.low_stock.map((item) => (
                <div key={item.id} className="flex items-center justify-between p-3 bg-red-50 rounded-lg">
                  <div>
                    <p className="font-medium text-gray-900">{item.name}</p>
                    <p className="text-sm text-gray-600">{item.category || 'Uncategorized'}</p>
                  </div>
                  <span className="text-sm text-red-600 font-medium">
                    {item.quantity} {item.unit}
                  </span>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-gray-500 text-center py-4">No low stock items</p>
          )}
        </div>
      </div>
    </div>
  );
}
