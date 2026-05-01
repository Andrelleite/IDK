# Quick Start Guide

Get your Smart Grocery Manager up and running in minutes!

## Prerequisites

Make sure you have these installed:
- **Python 3.11+** - [Download here](https://www.python.org/downloads/)
- **Node.js 18+** - [Download here](https://nodejs.org/)
- **Supabase Account** - [Sign up here](https://supabase.com)

## 🚀 Quick Setup (5 minutes)

### 1. Set Up Supabase

1. Create a new project at [supabase.com](https://supabase.com)
2. Go to SQL Editor and run the schema from `/database/schema.sql`
3. Get your API credentials from Project Settings → API

### 2. Configure Environment

**Backend:**
```bash
cd backend
cp .env.example .env
# Edit .env with your Supabase credentials
```

**Frontend:**
```bash
cd frontend
cp .env.example .env
# Edit .env with your Supabase credentials
```

### 3. Install Dependencies

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

**Frontend:**
```bash
cd frontend
npm install
```

### 4. Run the Application

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
uvicorn main:app --reload
```

Backend will run at: http://localhost:8000
API docs available at: http://localhost:8000/docs

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

Frontend will run at: http://localhost:3000

## 🐳 Docker Setup (Alternative)

If you prefer Docker:

```bash
docker-compose up
```

This will start:
- Backend at http://localhost:8000
- Frontend at http://localhost:3000
- PostgreSQL database

## 📱 First Steps

1. **Create an Account**
   - The app currently uses mock household IDs
   - Update the `HOUSEHOLD_ID` and `USER_ID` constants in the frontend pages
   - Replace with actual auth later

2. **Add Your First Item**
   - Click "Add Item" on the Inventory page
   - Or scan a barcode to quickly add items

3. **Create a Shopping List**
   - Go to Shopping Lists
   - Click "New List"
   - Add items to your list

4. **Explore Features**
   - Dashboard shows key metrics and alerts
   - Analytics tracks spending and waste
   - Price tracking helps find best deals

## 🔧 Configuration

### Update Household ID

In the frontend, find and update these constants:
- `/frontend/src/pages/Dashboard.tsx`
- `/frontend/src/pages/Inventory.tsx`
- `/frontend/src/pages/ShoppingLists.tsx`
- `/frontend/src/pages/Analytics.tsx`

```typescript
const HOUSEHOLD_ID = 'your-household-id-here';
const USER_ID = 'your-user-id-here';
```

### Create Household in Database

Run this in Supabase SQL Editor:

```sql
-- First, create a user in Supabase Auth
-- Then run this with your user ID:

INSERT INTO households (id, name, created_by)
VALUES (
  'your-household-id-here',
  'My Household',
  'your-user-id-here'
);
```

## 📚 Key Features to Try

### 1. Barcode Scanning
- Click "Scan Barcode" in Inventory
- Enter a product barcode (e.g., `012000161155`)
- Product details auto-populate from Open Food Facts

### 2. Expiration Tracking
- Add items with expiration dates
- Dashboard shows items expiring soon
- Get alerts 3 days before expiration

### 3. Shopping Lists
- Create multiple lists (Weekly, Monthly, etc.)
- Check off items as you shop
- Real-time sync across devices

### 4. Price Tracking
- Record prices when adding items
- Compare prices across stores
- Find best deals automatically

### 5. Analytics
- View spending by category
- Track food waste
- Monitor inventory trends

## 🎨 Customization

### Change Theme Colors

Edit `/frontend/tailwind.config.js`:

```javascript
theme: {
  extend: {
    colors: {
      primary: {
        // Change these values
        500: '#your-color',
        600: '#your-color',
      },
    },
  },
}
```

### Add More Categories

Update the category options in:
- `/frontend/src/pages/Inventory.tsx`
- `/frontend/src/components/AddItemModal.tsx`

## 🔒 Production Deployment

Before deploying to production:

1. **Security:**
   - Generate strong `SECRET_KEY` in backend `.env`
   - Use environment-specific Supabase keys
   - Enable HTTPS/SSL

2. **Environment Variables:**
   - Update API URLs for production
   - Configure CORS for your domain

3. **Database:**
   - Enable Supabase backups
   - Review RLS policies
   - Set up monitoring

4. **Frontend Build:**
   ```bash
   cd frontend
   npm run build
   ```

5. **Deploy:**
   - Backend: Heroku, Railway, DigitalOcean
   - Frontend: Vercel, Netlify, Cloudflare Pages
   - Or use Docker on any cloud platform

## 🆘 Troubleshooting

### Port Already in Use
```bash
# Find process using port 8000
lsof -i :8000  # macOS/Linux
netstat -ano | findstr :8000  # Windows

# Kill the process or use different port
uvicorn main:app --reload --port 8001
```

### Module Not Found Errors
```bash
# Backend
pip install -r requirements.txt

# Frontend
npm install
```

### Supabase Connection Issues
- Verify `.env` has correct Supabase URL and keys
- Check internet connection
- Ensure Supabase project is running

### Items Not Showing
- Check `HOUSEHOLD_ID` matches your database
- Verify RLS policies allow access
- Check browser console for errors

## 📖 Additional Resources

- **Full Documentation:** See [README.md](README.md)
- **Supabase Setup:** See [database/SUPABASE_SETUP.md](database/SUPABASE_SETUP.md)
- **API Documentation:** http://localhost:8000/docs (when running)

## 💡 Tips

1. **Use Barcode Scanner**: Most grocery items have barcodes for quick entry
2. **Set Expiration Dates**: Get helpful reminders before food goes bad
3. **Track Prices**: Record prices to find best deals over time
4. **Share Household**: Add family members to collaborate on lists
5. **Check Dashboard Daily**: Stay on top of expiring items and low stock

## 🎉 You're Ready!

Your Smart Grocery Manager is now set up and ready to use. Happy grocery managing!

---

**Need Help?** Create an issue on GitHub or check the full README for more details.
