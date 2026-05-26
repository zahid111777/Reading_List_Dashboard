"use client";
import { useEffect, useState } from "react";
import RoleGuard from "@/components/RoleGuard";
import Sidebar from "@/components/Sidebar";
import Navbar from "@/components/Navbar";
import api from "@/lib/api";
import { Users, BookOpen, BarChart3, Activity } from "lucide-react";
import Link from "next/link";

interface PlatformStats {
  total_users: number;
  total_books: number;
  total_logs: number;
  active_users_30d: number;
}

function AdminDashboard() {
  const [stats, setStats] = useState<PlatformStats | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const res = await api.get("/admin/stats");
        setStats(res.data);
      } catch (err) {
        console.error("Failed to fetch admin stats", err);
      } finally {
        setLoading(false);
      }
    };
    fetchStats();
  }, []);

  const statCards = stats
    ? [
        { label: "Total Users", value: stats.total_users, icon: Users, color: "bg-blue-500" },
        { label: "Total Books", value: stats.total_books, icon: BookOpen, color: "bg-green-500" },
        { label: "Total Logs", value: stats.total_logs, icon: BarChart3, color: "bg-purple-500" },
        { label: "Active (30d)", value: stats.active_users_30d, icon: Activity, color: "bg-orange-500" },
      ]
    : [];

  return (
    <div className="min-h-screen bg-[#FEFCE8]">
      <Sidebar />
      <div className="ml-64">
        <Navbar />
        <main className="p-6 max-w-5xl mx-auto space-y-8">
          <div className="flex items-center justify-between">
            <h1 className="text-2xl font-bold text-[#1E293B]">Admin Dashboard</h1>
            <Link
              href="/admin/users"
              className="px-4 py-2 bg-[#8B4513] text-white rounded-lg text-sm font-medium hover:bg-[#7A3C11] transition-colors"
            >
              Manage Users
            </Link>
          </div>

          {loading ? (
            <div className="flex items-center justify-center py-20">
              <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-[#8B4513]"></div>
            </div>
          ) : (
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4">
              {statCards.map((card) => {
                const Icon = card.icon;
                return (
                  <div
                    key={card.label}
                    className="bg-white rounded-lg shadow-sm border border-gray-100 p-5"
                  >
                    <div className="flex items-center gap-3">
                      <div className={`${card.color} p-2.5 rounded-lg`}>
                        <Icon className="w-5 h-5 text-white" />
                      </div>
                      <div>
                        <p className="text-2xl font-bold text-[#1E293B]">{card.value}</p>
                        <p className="text-xs text-gray-500">{card.label}</p>
                      </div>
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </main>
      </div>
    </div>
  );
}

export default function AdminPage() {
  return (
    <RoleGuard requiredRole="admin">
      <AdminDashboard />
    </RoleGuard>
  );
}
