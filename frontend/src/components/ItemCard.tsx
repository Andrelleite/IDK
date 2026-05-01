import { Trash2, Calendar, Package as PackageIcon, MapPin } from 'lucide-react';
import type { Item } from '@/types';
import { format } from 'date-fns';

interface ItemCardProps {
  item: Item;
  onDelete: (id: string) => void;
  onUpdate: () => void;
}

export default function ItemCard({ item, onDelete }: ItemCardProps) {
  const getLocationColor = (location: string) => {
    switch (location) {
      case 'fridge': return 'bg-blue-100 text-blue-800';
      case 'freezer': return 'bg-cyan-100 text-cyan-800';
      case 'pantry': return 'bg-amber-100 text-amber-800';
      default: return 'bg-gray-100 text-gray-800';
    }
  };

  const getExpirationStatus = () => {
    if (!item.days_until_expiration) return null;
    
    if (item.days_until_expiration < 0) {
      return { text: 'Expired', color: 'text-red-600 bg-red-50' };
    } else if (item.days_until_expiration <= 3) {
      return { text: `${item.days_until_expiration}d left`, color: 'text-orange-600 bg-orange-50' };
    } else if (item.days_until_expiration <= 7) {
      return { text: `${item.days_until_expiration}d left`, color: 'text-yellow-600 bg-yellow-50' };
    }
    return null;
  };

  const expirationStatus = getExpirationStatus();

  return (
    <div className="card hover:shadow-lg transition-shadow">
      <div className="flex items-start justify-between mb-3">
        <div className="flex-1">
          <h3 className="font-semibold text-gray-900 text-lg mb-1">{item.name}</h3>
          {item.category && (
            <span className="text-sm text-gray-600">{item.category}</span>
          )}
        </div>
        <button
          onClick={() => onDelete(item.id)}
          className="text-gray-400 hover:text-red-600 transition-colors"
        >
          <Trash2 className="h-5 w-5" />
        </button>
      </div>

      <div className="space-y-2 text-sm">
        <div className="flex items-center gap-2">
          <PackageIcon className="h-4 w-4 text-gray-400" />
          <span className="text-gray-700">
            {item.quantity} {item.unit}
          </span>
          {item.is_low_stock && (
            <span className="text-xs bg-red-100 text-red-700 px-2 py-0.5 rounded-full">
              Low Stock
            </span>
          )}
        </div>

        <div className="flex items-center gap-2">
          <MapPin className="h-4 w-4 text-gray-400" />
          <span className={`text-xs px-2 py-1 rounded-full ${getLocationColor(item.location)}`}>
            {item.location}
          </span>
        </div>

        {item.expiration_date && (
          <div className="flex items-center gap-2">
            <Calendar className="h-4 w-4 text-gray-400" />
            <span className="text-gray-700">
              Expires: {format(new Date(item.expiration_date), 'MMM dd, yyyy')}
            </span>
            {expirationStatus && (
              <span className={`text-xs px-2 py-0.5 rounded-full ${expirationStatus.color}`}>
                {expirationStatus.text}
              </span>
            )}
          </div>
        )}

        {item.purchase_price && (
          <div className="text-gray-600">
            Price: ${item.purchase_price.toFixed(2)}
          </div>
        )}
      </div>
    </div>
  );
}
