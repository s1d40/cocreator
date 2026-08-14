import { NextResponse } from 'next/server';
import { createClient } from '@/lib/supabase/server';

export async function POST(request: Request) {
  const supabase = await createClient();

  try {
    const body = await request.json();
    const { user_id, amount, reason } = body;

    if (!user_id || typeof amount !== 'number' || !reason) {
      return NextResponse.json({ error: 'Missing required parameters' }, { status: 400 });
    }

    const { data: profile, error: fetchError } = await supabase
      .from('profiles')
      .select('credits')
      .eq('id', user_id)
      .single();

    if (fetchError) throw fetchError;

    const newCredits = (profile?.credits || 0) + amount;

    const { error: updateError } = await supabase
      .from('profiles')
      .update({ credits: newCredits })
      .eq('id', user_id);

    if (updateError) throw updateError;

    const { error: logError } = await supabase
      .from('credit_logs')
      .insert({
        user_id,
        amount,
        reason,
      });

    if (logError) {
        console.warn('Failed to insert credit_log (table might not exist yet):', logError);
    }

    return NextResponse.json({ success: true, newCredits });
  } catch (error: any) {
    console.error('Error updating credits:', error);
    return NextResponse.json({ error: error.message }, { status: 500 });
  }
}
