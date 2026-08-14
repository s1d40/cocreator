import { NextResponse } from 'next/server';
import { createClient } from '@/lib/supabase/server';

export async function POST(request: Request) {
  const supabase = await createClient();

  try {
    const body = await request.json();
    const { key, value } = body;

    if (!key || value === undefined) {
      return NextResponse.json({ error: 'Missing key or value' }, { status: 400 });
    }

    const { data, error } = await supabase
      .from('system_settings')
      .upsert(
        { key, value, updated_at: new Date().toISOString() },
        { onConflict: 'key' }
      )
      .select();

    if (error) throw error;

    return NextResponse.json({ success: true, setting: data?.[0] });
  } catch (error: any) {
    console.error('Error updating system setting:', error);
    return NextResponse.json({ error: error.message }, { status: 500 });
  }
}
