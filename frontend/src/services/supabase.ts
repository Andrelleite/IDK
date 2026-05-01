import { createClient } from '@supabase/supabase-js';

const supabaseUrl = import.meta.env.VITE_SUPABASE_URL!;
const supabaseAnonKey = import.meta.env.VITE_SUPABASE_ANON_KEY!;

export const supabase = createClient(supabaseUrl, supabaseAnonKey);

// Real-time subscription helpers
export const subscribeToShoppingList = (
  listId: string,
  callback: (payload: any) => void
) => {
  return supabase
    .channel(`shopping_list_${listId}`)
    .on(
      'postgres_changes',
      {
        event: '*',
        schema: 'public',
        table: 'shopping_list_items',
        filter: `list_id=eq.${listId}`,
      },
      callback
    )
    .subscribe();
};

export const subscribeToItems = (
  householdId: string,
  callback: (payload: any) => void
) => {
  return supabase
    .channel(`items_${householdId}`)
    .on(
      'postgres_changes',
      {
        event: '*',
        schema: 'public',
        table: 'items',
        filter: `household_id=eq.${householdId}`,
      },
      callback
    )
    .subscribe();
};
