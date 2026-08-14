'use client';

import { useState } from 'react';
import { Card, CardContent, CardHeader, CardTitle, CardDescription } from '@/components/ui/card';
import { Label } from '@/components/ui/label';
import { Input } from '@/components/ui/input';
import { Button } from '@/components/ui/button';
import { useToast } from '@/hooks/use-toast';

export function SettingsForm() {
  const { toast } = useToast();
  const [carouselCost, setCarouselCost] = useState(1);
  const [freeQuota, setFreeQuota] = useState(5);
  const [loading, setLoading] = useState(false);

  const handleSave = async (key: string, value: any) => {
    setLoading(true);
    try {
      const res = await fetch('/api/admin/settings', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ key, value }),
      });
      const data = await res.json();
      if (data.error) throw new Error(data.error);

      toast({
        title: 'Settings Updated',
        description: `Successfully updated ${key} to ${value}.`,
      });
    } catch (error: any) {
      toast({
        title: 'Update failed',
        description: error.message,
        variant: 'destructive',
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
      <Card>
        <CardHeader>
          <CardTitle>Carousel Generation Cost</CardTitle>
          <CardDescription>Cost in credits per generation</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="flex gap-4">
            <Input
              type="number"
              value={carouselCost}
              onChange={(e) => setCarouselCost(Number(e.target.value))}
            />
            <Button onClick={() => handleSave('carousel_generation_cost', carouselCost)} disabled={loading}>
              Save
            </Button>
          </div>
        </CardContent>
      </Card>

      <Card>
        <CardHeader>
          <CardTitle>Free Quota</CardTitle>
          <CardDescription>Default credits for new users</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="flex gap-4">
            <Input
              type="number"
              value={freeQuota}
              onChange={(e) => setFreeQuota(Number(e.target.value))}
            />
            <Button onClick={() => handleSave('default_free_quota', freeQuota)} disabled={loading}>
              Save
            </Button>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
