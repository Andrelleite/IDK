# Project Structure

```
IDK/
│
├── backend/                          # Python FastAPI Backend
│   ├── app/
│   │   ├── api/                     # API route handlers
│   │   │   ├── __init__.py
│   │   │   ├── items.py             # Item management endpoints
│   │   │   ├── shopping_lists.py   # Shopping list endpoints
│   │   │   ├── prices.py            # Price tracking endpoints
│   │   │   ├── analytics.py         # Analytics endpoints
│   │   │   └── barcode.py           # Barcode lookup endpoints
│   │   │
│   │   ├── models/                  # Pydantic data models
│   │   │   ├── __init__.py
│   │   │   ├── item.py              # Item models
│   │   │   ├── shopping_list.py    # Shopping list models
│   │   │   ├── price.py             # Price models
│   │   │   └── store.py             # Store models
│   │   │
│   │   ├── services/                # Business logic layer
│   │   │   ├── __init__.py
│   │   │   ├── supabase_client.py  # Supabase client setup
│   │   │   ├── item_service.py     # Item operations
│   │   │   ├── shopping_list_service.py  # List operations
│   │   │   ├── price_service.py    # Price tracking logic
│   │   │   ├── barcode_service.py  # Barcode lookup logic
│   │   │   ├── analytics_service.py # Analytics computations
│   │   │   └── scheduler.py        # Background tasks
│   │   │
│   │   ├── __init__.py
│   │   └── config.py                # Configuration management
│   │
│   ├── main.py                      # FastAPI app entry point
│   ├── requirements.txt             # Python dependencies
│   ├── .env.example                 # Environment variables template
│   └── Dockerfile                   # Docker configuration
│
├── frontend/                         # React TypeScript Frontend
│   ├── public/
│   │   └── vite.svg                 # App icon
│   │
│   ├── src/
│   │   ├── components/              # Reusable React components
│   │   │   ├── Layout.tsx           # App layout with sidebar
│   │   │   ├── ItemCard.tsx         # Inventory item card
│   │   │   ├── AddItemModal.tsx    # Add item dialog
│   │   │   ├── BarcodeScannerModal.tsx  # Barcode scanner
│   │   │   └── ShoppingListCard.tsx # Shopping list card
│   │   │
│   │   ├── pages/                   # Page components
│   │   │   ├── Dashboard.tsx        # Main dashboard
│   │   │   ├── Inventory.tsx        # Inventory management
│   │   │   ├── ShoppingLists.tsx   # Shopping lists
│   │   │   └── Analytics.tsx        # Analytics & reports
│   │   │
│   │   ├── services/                # API service layer
│   │   │   ├── api.ts               # Axios configuration
│   │   │   ├── supabase.ts          # Supabase client & real-time
│   │   │   ├── items.ts             # Item API calls
│   │   │   ├── shopping-lists.ts   # Shopping list API calls
│   │   │   ├── barcode.ts           # Barcode API calls
│   │   │   └── analytics.ts         # Analytics API calls
│   │   │
│   │   ├── types/                   # TypeScript type definitions
│   │   │   └── index.ts             # All types
│   │   │
│   │   ├── App.tsx                  # Main app component
│   │   ├── main.tsx                 # React entry point
│   │   └── index.css                # Global styles
│   │
│   ├── index.html                   # HTML template
│   ├── package.json                 # Node dependencies
│   ├── tsconfig.json                # TypeScript config
│   ├── vite.config.ts               # Vite build config
│   ├── tailwind.config.js           # Tailwind CSS config
│   ├── postcss.config.js            # PostCSS config
│   ├── .env.example                 # Environment variables template
│   └── Dockerfile                   # Docker configuration
│
├── database/                         # Database related files
│   ├── schema.sql                   # Supabase database schema
│   └── SUPABASE_SETUP.md           # Supabase setup guide
│
├── .gitignore                        # Git ignore rules
├── docker-compose.yml               # Docker Compose configuration
├── README.md                         # Main documentation
├── QUICKSTART.md                     # Quick start guide
├── LICENSE                           # MIT License
└── package.json                      # Root package.json with scripts
```

## Key Directories Explained

### Backend (`/backend`)

**API Layer** (`app/api/`)
- Route handlers for all endpoints
- Request validation
- Response formatting
- Error handling

**Models** (`app/models/`)
- Pydantic models for data validation
- Request/response schemas
- Type definitions for Python

**Services** (`app/services/`)
- Business logic implementation
- Database operations via Supabase
- External API integrations (Open Food Facts)
- Background task scheduling

### Frontend (`/frontend`)

**Components** (`src/components/`)
- Reusable UI components
- Modals and dialogs
- Cards and list items
- Layout components

**Pages** (`src/pages/`)
- Full page views
- Route-specific components
- Page-level state management

**Services** (`src/services/`)
- API communication layer
- Supabase integration
- Real-time subscriptions
- Data fetching/mutations

**Types** (`src/types/`)
- TypeScript interfaces
- Type definitions matching backend models
- Ensures type safety across app

### Database (`/database`)

**schema.sql**
- Complete database schema
- All tables and relationships
- Indexes for performance
- Row Level Security policies
- Triggers and functions

**SUPABASE_SETUP.md**
- Step-by-step setup guide
- Configuration instructions
- Security best practices

## Technology Stack by Layer

### Backend Stack
```
┌─────────────────────────────────┐
│   FastAPI (Web Framework)      │
├─────────────────────────────────┤
│   Pydantic (Validation)         │
├─────────────────────────────────┤
│   Supabase Client (Database)    │
├─────────────────────────────────┤
│   APScheduler (Background Jobs) │
├─────────────────────────────────┤
│   External APIs                  │
│   - Open Food Facts             │
│   - Barcode Lookup              │
└─────────────────────────────────┘
```

### Frontend Stack
```
┌─────────────────────────────────┐
│   React 18 (UI Framework)      │
├─────────────────────────────────┤
│   TypeScript (Type Safety)      │
├─────────────────────────────────┤
│   Vite (Build Tool)             │
├─────────────────────────────────┤
│   TailwindCSS (Styling)         │
├─────────────────────────────────┤
│   Axios (HTTP Client)           │
├─────────────────────────────────┤
│   Supabase JS (Database)        │
├─────────────────────────────────┤
│   React Router (Navigation)     │
├─────────────────────────────────┤
│   React Query (Data Fetching)   │
├─────────────────────────────────┤
│   date-fns (Date Utilities)     │
└─────────────────────────────────┘
```

### Database Stack
```
┌─────────────────────────────────┐
│   Supabase (Backend as Service) │
├─────────────────────────────────┤
│   PostgreSQL (Database)         │
├─────────────────────────────────┤
│   Row Level Security (RLS)      │
├─────────────────────────────────┤
│   Realtime Subscriptions        │
├─────────────────────────────────┤
│   Auth & User Management        │
└─────────────────────────────────┘
```

## Data Flow

### Adding an Item
```
User Input (Frontend)
    ↓
Form Validation (React)
    ↓
API Call (Axios)
    ↓
Backend Route (FastAPI)
    ↓
Pydantic Validation
    ↓
Service Layer Logic
    ↓
Supabase Insert
    ↓
Database Storage (PostgreSQL)
    ↓
Response to Frontend
    ↓
UI Update (React State)
```

### Real-time Shopping List Sync
```
User A Updates List
    ↓
API Call to Backend
    ↓
Database Update
    ↓
Supabase Realtime Trigger
    ↓
WebSocket Event
    ↓
User B's Client Receives Update
    ↓
UI Auto-Updates
```

## Key Features Implementation

### 🔍 Barcode Scanning
- **Frontend**: `BarcodeScannerModal.tsx`
- **Backend**: `barcode_service.py` + `barcode.py` API
- **External**: Open Food Facts API integration

### 📦 Inventory Management
- **Frontend**: `Inventory.tsx` + `ItemCard.tsx`
- **Backend**: `item_service.py` + `items.py` API
- **Features**: CRUD operations, filtering, low stock alerts

### 🛒 Shopping Lists
- **Frontend**: `ShoppingLists.tsx` + `ShoppingListCard.tsx`
- **Backend**: `shopping_list_service.py` + `shopping_lists.py` API
- **Features**: Real-time sync, item checking, progress tracking

### 💰 Price Tracking
- **Backend**: `price_service.py` + `prices.py` API
- **Features**: Price history, store comparison, best deals

### 📊 Analytics
- **Frontend**: `Analytics.tsx`
- **Backend**: `analytics_service.py` + `analytics.py` API
- **Features**: Spending trends, waste tracking, insights

### ⏰ Expiration Tracking
- **Backend**: `scheduler.py` (background jobs)
- **Features**: Automatic notifications, expiring soon alerts

## Configuration Files

| File | Purpose |
|------|---------|
| `backend/.env` | Backend environment variables |
| `frontend/.env` | Frontend environment variables |
| `docker-compose.yml` | Multi-container Docker setup |
| `backend/Dockerfile` | Backend container config |
| `frontend/Dockerfile` | Frontend container config |
| `tsconfig.json` | TypeScript compiler options |
| `vite.config.ts` | Vite build configuration |
| `tailwind.config.js` | Tailwind CSS customization |

## Entry Points

| Component | File | Port |
|-----------|------|------|
| Backend API | `backend/main.py` | 8000 |
| Frontend App | `frontend/src/main.tsx` | 3000 |
| API Docs | Auto-generated | 8000/docs |

## Development Workflow

1. **Start Backend**: `cd backend && uvicorn main:app --reload`
2. **Start Frontend**: `cd frontend && npm run dev`
3. **Access App**: http://localhost:3000
4. **View API Docs**: http://localhost:8000/docs

Or use Docker:
```bash
docker-compose up
```

---

This structure follows best practices for:
- ✅ Separation of concerns
- ✅ Scalable architecture
- ✅ Type safety
- ✅ Maintainable codebase
- ✅ Clear organization
