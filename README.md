# 🛒 Smart Grocery & Inventory Manager

A comprehensive grocery and inventory management system with real-time sync, barcode scanning, expiration tracking, and intelligent price comparison.

## ✨ Features

### 📦 Smart Inventory
- **Barcode/QR Scanning**: Instantly add items by scanning
- **Stock Tracking**: Real-time inventory levels with low-stock alerts
- **Expiration Tracking**: Get notified before items expire
- **Pantry Visualization**: See what's in stock at a glance

### 🛍️ Intelligent Shopping
- **Shared Lists**: Real-time sync across family members
- **Price Tracking**: Compare prices across multiple stores
- **Smart Suggestions**: Auto-replenishment based on usage patterns
- **Store Optimization**: Organize lists by store layout

### 📊 Analytics & Insights
- **Spending Tracker**: Monitor grocery expenses
- **Waste Reduction**: Track and reduce food waste
- **Usage Patterns**: AI-powered consumption analytics

## 🚀 Tech Stack

### Backend
- **FastAPI**: Modern Python web framework
- **Supabase**: Real-time database and authentication
- **PostgreSQL**: Robust data storage
- **APScheduler**: Background task scheduling

### Frontend
- **React 18**: Modern UI library
- **TypeScript**: Type-safe development
- **Vite**: Lightning-fast build tool
- **TailwindCSS**: Utility-first styling
- **Zustand**: Lightweight state management
- **React Query**: Powerful data fetching

### External APIs
- **Open Food Facts**: Product information database
- **Barcode Lookup**: Product details from barcodes

## 📁 Project Structure

```
IDK/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/            # API routes
│   │   ├── models/         # Data models
│   │   ├── services/       # Business logic
│   │   ├── utils/          # Utilities
│   │   └── config.py       # Configuration
│   ├── requirements.txt
│   └── main.py
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/    # React components
│   │   ├── pages/         # Page components
│   │   ├── hooks/         # Custom hooks
│   │   ├── store/         # State management
│   │   ├── services/      # API services
│   │   └── types/         # TypeScript types
│   ├── package.json
│   └── vite.config.ts
├── docker-compose.yml
└── README.md
```

## 🛠️ Setup Instructions

### Prerequisites
- Python 3.11+
- Node.js 18+
- Docker (optional)
- Supabase account

### Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment:**
   ```bash
   cp .env.example .env
   # Edit .env with your Supabase credentials
   ```

5. **Run the server:**
   ```bash
   uvicorn main:app --reload
   ```

   API will be available at `http://localhost:8000`
   Docs at `http://localhost:8000/docs`

### Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Configure environment:**
   ```bash
   cp .env.example .env
   # Edit .env with your API and Supabase URLs
   ```

4. **Run development server:**
   ```bash
   npm run dev
   ```

   App will be available at `http://localhost:3000`

### Using Docker

Run the entire stack with one command:

```bash
docker-compose up
```

## 🗄️ Database Schema

### Supabase Tables

**users**
- id (UUID, PK)
- email (string)
- full_name (string)
- created_at (timestamp)

**households**
- id (UUID, PK)
- name (string)
- created_by (UUID, FK → users)
- created_at (timestamp)

**household_members**
- household_id (UUID, FK)
- user_id (UUID, FK)
- role (enum: admin, member)

**items**
- id (UUID, PK)
- household_id (UUID, FK)
- name (string)
- barcode (string)
- category (string)
- quantity (integer)
- unit (string)
- expiration_date (date)
- purchase_date (date)
- purchase_price (decimal)
- store_name (string)
- location (string) -- pantry, fridge, freezer
- image_url (string)
- created_at (timestamp)
- updated_at (timestamp)

**shopping_lists**
- id (UUID, PK)
- household_id (UUID, FK)
- name (string)
- created_by (UUID, FK → users)
- created_at (timestamp)

**shopping_list_items**
- id (UUID, PK)
- list_id (UUID, FK)
- name (string)
- quantity (integer)
- unit (string)
- checked (boolean)
- priority (enum: low, medium, high)
- category (string)
- estimated_price (decimal)
- notes (text)
- created_at (timestamp)

**stores**
- id (UUID, PK)
- name (string)
- address (text)
- created_by (UUID, FK → users)

**price_history**
- id (UUID, PK)
- item_name (string)
- barcode (string)
- store_id (UUID, FK)
- price (decimal)
- recorded_at (timestamp)

**usage_logs**
- id (UUID, PK)
- item_id (UUID, FK)
- quantity_used (integer)
- used_at (timestamp)

## 🔌 API Endpoints

### Items
- `GET /api/items` - Get all items
- `POST /api/items` - Add new item
- `GET /api/items/{id}` - Get item details
- `PUT /api/items/{id}` - Update item
- `DELETE /api/items/{id}` - Delete item
- `POST /api/items/scan` - Add item by barcode

### Shopping Lists
- `GET /api/lists` - Get all shopping lists
- `POST /api/lists` - Create new list
- `GET /api/lists/{id}` - Get list details
- `PUT /api/lists/{id}` - Update list
- `DELETE /api/lists/{id}` - Delete list
- `POST /api/lists/{id}/items` - Add item to list
- `PUT /api/lists/{id}/items/{item_id}` - Update list item

### Price Tracking
- `GET /api/prices` - Get price history
- `POST /api/prices` - Record new price
- `GET /api/prices/compare` - Compare prices across stores

### Analytics
- `GET /api/analytics/expiring-soon` - Items expiring soon
- `GET /api/analytics/low-stock` - Low stock items
- `GET /api/analytics/spending` - Spending trends
- `GET /api/analytics/waste` - Food waste statistics

## 🎯 Usage Examples

### Scanning a Barcode

```typescript
import { BarcodeScanner } from './components/BarcodeScanner';

function AddItemPage() {
  const handleScan = async (barcode: string) => {
    const item = await api.items.scanBarcode(barcode);
    // Item details auto-populated from database
  };
  
  return <BarcodeScanner onScan={handleScan} />;
}
```

### Real-time Shopping List Sync

```typescript
import { useShoppingList } from './hooks/useShoppingList';

function ShoppingList() {
  const { items, addItem, toggleItem } = useShoppingList('list-id');
  
  // Changes sync automatically across all devices
  return (
    <div>
      {items.map(item => (
        <ItemCard 
          key={item.id}
          item={item}
          onToggle={() => toggleItem(item.id)}
        />
      ))}
    </div>
  );
}
```

## 🔔 Notifications

The system automatically sends notifications for:
- Items expiring within 3 days
- Low stock alerts (< 2 items)
- Price drops at tracked stores
- Shopping list reminders

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📝 License

MIT License - feel free to use this project however you'd like!

## 🐛 Known Issues

- Barcode scanning requires camera permissions
- Some barcodes may not be in the Open Food Facts database
- Price tracking requires manual store selection

## 🔮 Future Enhancements

- [ ] Recipe integration with auto-shopping lists
- [ ] Meal planning calendar
- [ ] Voice-activated commands
- [ ] Store aisle optimization
- [ ] AI-powered waste reduction suggestions
- [ ] Nutrition tracking integration

## 📧 Support

For questions or issues, please open a GitHub issue.

---

Built with ❤️ for smarter grocery management
