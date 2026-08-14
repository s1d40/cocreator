export type Project = {
  id: string;
  topic: string;
  videoUrl?: string;
  summary?: string;
  status: 'generating' | 'completed' | 'error';
  aspectRatio: '16:9' | '9:16';
  voice: string;
  error?: string;
};

export type Profile = {
  id: string;
  email?: string;
  is_admin: boolean;
  credits: number;
  plan: 'free' | 'pro' | 'agency';
  created_at?: string;
};

export type SystemSetting = {
  key: string;
  value: any;
  description?: string;
  updated_at?: string;
};

export type CreditLog = {
  id?: string;
  user_id: string;
  amount: number;
  reason: string;
  created_at?: string;
};