-- Supabase Database Schema for Smart Grocery Manager

-- Enable UUID extension
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Users table (managed by Supabase Auth, but we can reference it)
-- CREATE TABLE IF NOT EXISTS auth.users (...) -- Managed by Supabase

-- Households table
CREATE TABLE households (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  name VARCHAR(200) NOT NULL,
  created_by UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Household members (for multi-user households)
CREATE TABLE household_members (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  household_id UUID NOT NULL REFERENCES households(id) ON DELETE CASCADE,
  user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
  role VARCHAR(20) DEFAULT 'member' CHECK (role IN ('admin', 'member')),
  joined_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  UNIQUE(household_id, user_id)
);

-- Items table
CREATE TABLE items (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  household_id UUID NOT NULL REFERENCES households(id) ON DELETE CASCADE,
  name VARCHAR(200) NOT NULL,
  barcode VARCHAR(50),
  category VARCHAR(100),
  quantity INTEGER DEFAULT 1 CHECK (quantity >= 0),
  unit VARCHAR(50) DEFAULT 'piece',
  expiration_date DATE,
  purchase_date DATE,
  purchase_price DECIMAL(10, 2) CHECK (purchase_price >= 0),
  store_name VARCHAR(200),
  location VARCHAR(50) DEFAULT 'pantry' CHECK (location IN ('pantry', 'fridge', 'freezer')),
  image_url TEXT,
  notes TEXT,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Shopping lists table
CREATE TABLE shopping_lists (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  household_id UUID NOT NULL REFERENCES households(id) ON DELETE CASCADE,
  name VARCHAR(200) NOT NULL,
  created_by UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Shopping list items table
CREATE TABLE shopping_list_items (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  list_id UUID NOT NULL REFERENCES shopping_lists(id) ON DELETE CASCADE,
  name VARCHAR(200) NOT NULL,
  quantity INTEGER DEFAULT 1 CHECK (quantity >= 0),
  unit VARCHAR(50) DEFAULT 'piece',
  checked BOOLEAN DEFAULT FALSE,
  priority VARCHAR(20) DEFAULT 'medium' CHECK (priority IN ('low', 'medium', 'high')),
  category VARCHAR(100),
  estimated_price DECIMAL(10, 2) CHECK (estimated_price >= 0),
  notes TEXT,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Stores table
CREATE TABLE stores (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  name VARCHAR(200) NOT NULL,
  address TEXT,
  phone VARCHAR(50),
  website TEXT,
  created_by UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Price history table
CREATE TABLE price_history (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  item_name VARCHAR(200) NOT NULL,
  barcode VARCHAR(50),
  price DECIMAL(10, 2) NOT NULL CHECK (price >= 0),
  unit VARCHAR(50),
  store_id UUID REFERENCES stores(id) ON DELETE SET NULL,
  store_name VARCHAR(200),
  recorded_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Usage logs table (for tracking consumption)
CREATE TABLE usage_logs (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
  item_id UUID NOT NULL REFERENCES items(id) ON DELETE CASCADE,
  quantity_used INTEGER NOT NULL CHECK (quantity_used > 0),
  used_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Indexes for better query performance
CREATE INDEX idx_items_household ON items(household_id);
CREATE INDEX idx_items_expiration ON items(expiration_date);
CREATE INDEX idx_items_barcode ON items(barcode);
CREATE INDEX idx_items_category ON items(category);
CREATE INDEX idx_shopping_lists_household ON shopping_lists(household_id);
CREATE INDEX idx_shopping_list_items_list ON shopping_list_items(list_id);
CREATE INDEX idx_price_history_item ON price_history(item_name, barcode);
CREATE INDEX idx_price_history_store ON price_history(store_id);
CREATE INDEX idx_price_history_date ON price_history(recorded_at);
CREATE INDEX idx_usage_logs_item ON usage_logs(item_id);

-- Function to update updated_at timestamp
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
  NEW.updated_at = NOW();
  RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Trigger to auto-update updated_at on items table
CREATE TRIGGER update_items_updated_at
BEFORE UPDATE ON items
FOR EACH ROW
EXECUTE FUNCTION update_updated_at_column();

-- Trigger to auto-update updated_at on households table
CREATE TRIGGER update_households_updated_at
BEFORE UPDATE ON households
FOR EACH ROW
EXECUTE FUNCTION update_updated_at_column();

-- Row Level Security (RLS) Policies

-- Enable RLS on all tables
ALTER TABLE households ENABLE ROW LEVEL SECURITY;
ALTER TABLE household_members ENABLE ROW LEVEL SECURITY;
ALTER TABLE items ENABLE ROW LEVEL SECURITY;
ALTER TABLE shopping_lists ENABLE ROW LEVEL SECURITY;
ALTER TABLE shopping_list_items ENABLE ROW LEVEL SECURITY;
ALTER TABLE stores ENABLE ROW LEVEL SECURITY;
ALTER TABLE price_history ENABLE ROW LEVEL SECURITY;
ALTER TABLE usage_logs ENABLE ROW LEVEL SECURITY;

-- Households: Users can only see households they're members of
CREATE POLICY "Users can view their households"
  ON households FOR SELECT
  USING (
    created_by = auth.uid() OR
    id IN (SELECT household_id FROM household_members WHERE user_id = auth.uid())
  );

CREATE POLICY "Users can create households"
  ON households FOR INSERT
  WITH CHECK (created_by = auth.uid());

CREATE POLICY "Admins can update their households"
  ON households FOR UPDATE
  USING (
    created_by = auth.uid() OR
    id IN (
      SELECT household_id FROM household_members 
      WHERE user_id = auth.uid() AND role = 'admin'
    )
  );

-- Items: Users can only access items from their households
CREATE POLICY "Users can view household items"
  ON items FOR SELECT
  USING (
    household_id IN (
      SELECT id FROM households WHERE created_by = auth.uid()
      UNION
      SELECT household_id FROM household_members WHERE user_id = auth.uid()
    )
  );

CREATE POLICY "Users can create items in their households"
  ON items FOR INSERT
  WITH CHECK (
    household_id IN (
      SELECT id FROM households WHERE created_by = auth.uid()
      UNION
      SELECT household_id FROM household_members WHERE user_id = auth.uid()
    )
  );

CREATE POLICY "Users can update items in their households"
  ON items FOR UPDATE
  USING (
    household_id IN (
      SELECT id FROM households WHERE created_by = auth.uid()
      UNION
      SELECT household_id FROM household_members WHERE user_id = auth.uid()
    )
  );

CREATE POLICY "Users can delete items in their households"
  ON items FOR DELETE
  USING (
    household_id IN (
      SELECT id FROM households WHERE created_by = auth.uid()
      UNION
      SELECT household_id FROM household_members WHERE user_id = auth.uid()
    )
  );

-- Similar policies for shopping lists
CREATE POLICY "Users can view household shopping lists"
  ON shopping_lists FOR SELECT
  USING (
    household_id IN (
      SELECT id FROM households WHERE created_by = auth.uid()
      UNION
      SELECT household_id FROM household_members WHERE user_id = auth.uid()
    )
  );

CREATE POLICY "Users can create shopping lists in their households"
  ON shopping_lists FOR INSERT
  WITH CHECK (
    household_id IN (
      SELECT id FROM households WHERE created_by = auth.uid()
      UNION
      SELECT household_id FROM household_members WHERE user_id = auth.uid()
    )
  );

CREATE POLICY "Users can update shopping lists in their households"
  ON shopping_lists FOR UPDATE
  USING (
    household_id IN (
      SELECT id FROM households WHERE created_by = auth.uid()
      UNION
      SELECT household_id FROM household_members WHERE user_id = auth.uid()
    )
  );

CREATE POLICY "Users can delete shopping lists in their households"
  ON shopping_lists FOR DELETE
  USING (
    household_id IN (
      SELECT id FROM households WHERE created_by = auth.uid()
      UNION
      SELECT household_id FROM household_members WHERE user_id = auth.uid()
    )
  );

-- Shopping list items: Access based on parent shopping list
CREATE POLICY "Users can view shopping list items"
  ON shopping_list_items FOR SELECT
  USING (
    list_id IN (
      SELECT id FROM shopping_lists WHERE household_id IN (
        SELECT id FROM households WHERE created_by = auth.uid()
        UNION
        SELECT household_id FROM household_members WHERE user_id = auth.uid()
      )
    )
  );

CREATE POLICY "Users can create shopping list items"
  ON shopping_list_items FOR INSERT
  WITH CHECK (
    list_id IN (
      SELECT id FROM shopping_lists WHERE household_id IN (
        SELECT id FROM households WHERE created_by = auth.uid()
        UNION
        SELECT household_id FROM household_members WHERE user_id = auth.uid()
      )
    )
  );

CREATE POLICY "Users can update shopping list items"
  ON shopping_list_items FOR UPDATE
  USING (
    list_id IN (
      SELECT id FROM shopping_lists WHERE household_id IN (
        SELECT id FROM households WHERE created_by = auth.uid()
        UNION
        SELECT household_id FROM household_members WHERE user_id = auth.uid()
      )
    )
  );

CREATE POLICY "Users can delete shopping list items"
  ON shopping_list_items FOR DELETE
  USING (
    list_id IN (
      SELECT id FROM shopping_lists WHERE household_id IN (
        SELECT id FROM households WHERE created_by = auth.uid()
        UNION
        SELECT household_id FROM household_members WHERE user_id = auth.uid()
      )
    )
  );

-- Price history: All authenticated users can read and write
CREATE POLICY "Authenticated users can view price history"
  ON price_history FOR SELECT
  USING (auth.role() = 'authenticated');

CREATE POLICY "Authenticated users can add price history"
  ON price_history FOR INSERT
  WITH CHECK (auth.role() = 'authenticated');

-- Stores: All authenticated users can view, only creators can modify
CREATE POLICY "Authenticated users can view stores"
  ON stores FOR SELECT
  USING (auth.role() = 'authenticated');

CREATE POLICY "Users can create stores"
  ON stores FOR INSERT
  WITH CHECK (created_by = auth.uid());

-- Insert sample data (optional - for testing)
-- You would typically do this after creating your first user

-- INSERT INTO households (id, name, created_by) 
-- VALUES ('00000000-0000-0000-0000-000000000001', 'Sample Household', 'user-id-here');

-- INSERT INTO items (household_id, name, category, quantity, location)
-- VALUES 
--   ('00000000-0000-0000-0000-000000000001', 'Milk', 'Dairy', 1, 'fridge'),
--   ('00000000-0000-0000-0000-000000000001', 'Bread', 'Bakery', 1, 'pantry'),
--   ('00000000-0000-0000-0000-000000000001', 'Chicken', 'Meat', 2, 'freezer');
