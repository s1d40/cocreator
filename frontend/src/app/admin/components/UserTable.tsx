'use client';

import { useState, useEffect } from 'react';
import {
  Table,
  TableBody,
  TableCell,
  TableHead,
  TableHeader,
  TableRow,
} from '@/components/ui/table';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import {
  Dialog,
  DialogContent,
  DialogHeader,
  DialogTitle,
  DialogTrigger,
} from '@/components/ui/dialog';
import { Label } from '@/components/ui/label';
import { Profile } from '@/lib/types';
import { useToast } from '@/hooks/use-toast';

export function UserTable() {
  const [users, setUsers] = useState<Profile[]>([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState('');
  const [page, setPage] = useState(1);
  const [totalPages, setTotalPages] = useState(1);
  const { toast } = useToast();

  const [selectedUserId, setSelectedUserId] = useState<string | null>(null);
  const [creditAmount, setCreditAmount] = useState(0);
  const [creditReason, setCreditReason] = useState('');
  const [isModalOpen, setIsModalOpen] = useState(false);

  const fetchUsers = async () => {
    setLoading(true);
    try {
      const res = await fetch(`/api/admin/users?page=${page}&query=${search}`);
      const data = await res.json();
      if (data.error) throw new Error(data.error);
      setUsers(data.users || []);
      setTotalPages(data.totalPages || 1);
    } catch (error: any) {
      toast({
        title: 'Error fetching users',
        description: error.message,
        variant: 'destructive',
      });
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchUsers();
  }, [page, search]);

  const handleInjectCredits = async () => {
    if (!selectedUserId) return;
    try {
      const res = await fetch('/api/admin/users/credits', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          user_id: selectedUserId,
          amount: creditAmount,
          reason: creditReason || 'Manual injection by admin',
        }),
      });
      const data = await res.json();
      if (data.error) throw new Error(data.error);

      toast({
        title: 'Success',
        description: `Credits updated. New balance: ${data.newCredits}`,
      });

      setUsers((prevUsers) =>
        prevUsers.map((u) =>
          u.id === selectedUserId ? { ...u, credits: data.newCredits } : u
        )
      );

      setIsModalOpen(false);
      setCreditAmount(0);
      setCreditReason('');
    } catch (error: any) {
      toast({
        title: 'Error injecting credits',
        description: error.message,
        variant: 'destructive',
      });
    }
  };

  return (
    <div className="space-y-4">
      <div className="flex justify-between items-center">
        <Input
          placeholder="Search by email or ID..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          className="max-w-sm"
        />
      </div>

      <div className="rounded-md border">
        <Table>
          <TableHeader>
            <TableRow>
              <TableHead>Email</TableHead>
              <TableHead>Plan</TableHead>
              <TableHead>Credits</TableHead>
              <TableHead className="text-right">Actions</TableHead>
            </TableRow>
          </TableHeader>
          <TableBody>
            {loading ? (
              <TableRow>
                <TableCell colSpan={4} className="text-center">Loading...</TableCell>
              </TableRow>
            ) : users.length === 0 ? (
              <TableRow>
                <TableCell colSpan={4} className="text-center">No users found.</TableCell>
              </TableRow>
            ) : (
              users.map((user) => (
                <TableRow key={user.id}>
                  <TableCell>{user.email || 'N/A'}</TableCell>
                  <TableCell className="capitalize">{user.plan}</TableCell>
                  <TableCell>{user.credits}</TableCell>
                  <TableCell className="text-right">
                    <Dialog open={isModalOpen && selectedUserId === user.id} onOpenChange={(open) => {
                      setIsModalOpen(open);
                      if (open) setSelectedUserId(user.id);
                      else setSelectedUserId(null);
                    }}>
                      <DialogTrigger asChild>
                        <Button variant="outline" size="sm">Manage Credits</Button>
                      </DialogTrigger>
                      <DialogContent>
                        <DialogHeader>
                          <DialogTitle>Manage Credits for {user.email}</DialogTitle>
                        </DialogHeader>
                        <div className="grid gap-4 py-4">
                          <div className="grid grid-cols-4 items-center gap-4">
                            <Label htmlFor="amount" className="text-right">Amount</Label>
                            <Input
                              id="amount"
                              type="number"
                              value={creditAmount}
                              onChange={(e) => setCreditAmount(Number(e.target.value))}
                              className="col-span-3"
                              placeholder="e.g., 50 or -10"
                            />
                          </div>
                          <div className="grid grid-cols-4 items-center gap-4">
                            <Label htmlFor="reason" className="text-right">Reason</Label>
                            <Input
                              id="reason"
                              value={creditReason}
                              onChange={(e) => setCreditReason(e.target.value)}
                              className="col-span-3"
                              placeholder="Reason for change"
                            />
                          </div>
                        </div>
                        <Button onClick={handleInjectCredits}>Confirm</Button>
                      </DialogContent>
                    </Dialog>
                  </TableCell>
                </TableRow>
              ))
            )}
          </TableBody>
        </Table>
      </div>

      <div className="flex justify-between items-center">
        <Button
          variant="outline"
          disabled={page === 1}
          onClick={() => setPage(p => Math.max(1, p - 1))}
        >
          Previous
        </Button>
        <span>Page {page} of {totalPages}</span>
        <Button
          variant="outline"
          disabled={page >= totalPages}
          onClick={() => setPage(p => p + 1)}
        >
          Next
        </Button>
      </div>
    </div>
  );
}
