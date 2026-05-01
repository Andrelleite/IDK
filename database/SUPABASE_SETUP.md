# Supabase Setup Guide

This document provides step-by-step instructions for setting up your Supabase database for the Smart Grocery Manager application.

## Prerequisites

- A Supabase account (sign up at https://supabase.com)
- Project created in Supabase

## Step 1: Create a New Project

1. Go to https://app.supabase.com
2. Click "New Project"
3. Fill in:
   - Project name: `grocery-manager` (or your preferred name)
   - Database password: (generate a strong password)
   - Region: (choose closest to your users)
4. Click "Create new project"
5. Wait for the project to be provisioned (~2 minutes)

## Step 2: Run the Database Schema

1. In your Supabase project dashboard, go to the **SQL Editor**
2. Click "New Query"
3. Copy the entire contents of `/database/schema.sql`
4. Paste it into the SQL editor
5. Click "Run" to execute the schema

This will create all necessary tables, indexes, and Row Level Security (RLS) policies.

## Step 3: Get Your API Credentials

1. Go to **Project Settings** (gear icon in sidebar)
2. Navigate to **API** section
3. You'll need these values:
   - **Project URL**: Your Supabase URL (e.g., `https://xxxxx.supabase.co`)
   - **anon/public key**: Your public API key
   - **service_role key**: Your service role key (keep this secret!)

## Step 4: Configure Environment Variables

### Backend Configuration

Edit `backend/.env`:

```bash
cp backend/.env.example backend/.env
```

Then update:
```bash
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key-here
SUPABASE_SERVICE_KEY=your-service-role-key-here
SECRET_KEY=generate-a-random-secret-key
```

### Frontend Configuration

Edit `frontend/.env`:

```bash
cp frontend/.env.example frontend/.env
```

Then update:
```bash
VITE_API_URL=http://localhost:8000
VITE_SUPABASE_URL=https://your-project.supabase.co
VITE_SUPABASE_ANON_KEY=your-anon-key-here
```

## Step 5: Enable Realtime (Optional but Recommended)

For real-time shopping list sync:

1. Go to **Database** → **Replication**
2. Enable replication for these tables:
   - `shopping_lists`
   - `shopping_list_items`
   - `items`

## Step 6: Set Up Authentication

1. Go to **Authentication** → **Providers**
2. Enable your preferred auth methods:
   - **Email**: Enable email/password authentication
   - **OAuth**: Configure Google, GitHub, etc. (optional)

3. Configure email templates (optional):
   - Go to **Authentication** → **Email Templates**
   - Customize signup, reset password templates

## Step 7: Create Your First User

You have two options:

### Option A: Through the UI
1. Go to **Authentication** → **Users**
2. Click "Add user"
3. Enter email and password
4. The user will be created in `auth.users`

### Option B: Through Sign Up Flow
1. Start your frontend application
2. Use the signup form to create an account
3. Verify email if email confirmation is enabled

## Step 8: Create Initial Household

After creating a user, you'll need to create a household:

```sql
-- Run this in the SQL Editor
-- Replace 'user-id-here' with your actual user ID from auth.users

INSERT INTO households (id, name, created_by)
VALUES (
  '00000000-0000-0000-0000-000000000001',
  'My Household',
  'user-id-here'
);
```

## Step 9: Add Sample Data (Optional)

To test the application with sample data:

```sql
-- Add sample items
INSERT INTO items (household_id, name, category, quantity, unit, location, purchase_price, expiration_date)
VALUES 
  ('00000000-0000-0000-0000-000000000001', 'Milk', 'Dairy', 2, 'liter', 'fridge', 4.99, CURRENT_DATE + INTERVAL '5 days'),
  ('00000000-0000-0000-0000-000000000001', 'Bread', 'Bakery', 1, 'loaf', 'pantry', 3.49, CURRENT_DATE + INTERVAL '3 days'),
  ('00000000-0000-0000-0000-000000000001', 'Chicken Breast', 'Meat', 1, 'kg', 'freezer', 12.99, CURRENT_DATE + INTERVAL '30 days'),
  ('00000000-0000-0000-0000-000000000001', 'Apples', 'Produce', 6, 'piece', 'fridge', 5.99, CURRENT_DATE + INTERVAL '7 days');

-- Add a sample shopping list
INSERT INTO shopping_lists (id, household_id, name, created_by)
VALUES (
  '00000000-0000-0000-0000-000000000002',
  '00000000-0000-0000-0000-000000000001',
  'Weekly Groceries',
  'user-id-here'
);

-- Add items to the shopping list
INSERT INTO shopping_list_items (list_id, name, quantity, unit, checked, priority)
VALUES 
  ('00000000-0000-0000-0000-000000000002', 'Eggs', 12, 'piece', false, 'high'),
  ('00000000-0000-0000-0000-000000000002', 'Tomatoes', 1, 'kg', false, 'medium'),
  ('00000000-0000-0000-0000-000000000002', 'Orange Juice', 1, 'liter', false, 'low');
```

## Step 10: Verify Setup

Test your setup:

1. Start the backend: `cd backend && uvicorn main:app --reload`
2. Visit API docs: http://localhost:8000/docs
3. Start the frontend: `cd frontend && npm run dev`
4. Visit app: http://localhost:3000
5. Try logging in with your test user
6. Verify you can see and interact with items/lists

## Troubleshooting

### "relation does not exist" errors
- Make sure you ran the schema.sql file completely
- Check the SQL Editor for any errors during schema creation

### Authentication issues
- Verify your Supabase keys are correct in `.env` files
- Check that RLS policies are enabled
- Make sure you created a user in Supabase Auth

### Cannot see data
- Verify your household_id matches in both the database and code
- Check RLS policies are allowing access
- Verify user is authenticated

### Real-time not working
- Ensure replication is enabled for the tables
- Check that Supabase client is properly initialized
- Verify network connection to Supabase

## Security Best Practices

1. **Never commit `.env` files** to version control
2. **Keep service_role key secret** - only use on backend
3. **Use anon key on frontend** - it's safe for client-side
4. **Enable RLS** on all tables (already done in schema)
5. **Review RLS policies** to ensure users can only access their data
6. **Use strong passwords** for database and accounts
7. **Enable MFA** on your Supabase account

## Next Steps

- Configure email templates for password reset
- Set up OAuth providers (Google, GitHub, etc.)
- Configure database backups
- Set up monitoring and alerts
- Review and adjust RLS policies for your use case

## Support

- Supabase Docs: https://supabase.com/docs
- Supabase Discord: https://discord.supabase.com
- Project Issues: Create an issue in your GitHub repo

---

For more information, see the main [README.md](../README.md)
