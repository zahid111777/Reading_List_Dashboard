"use client";
import { useEffect } from "react";
import Sidebar from "@/components/Sidebar";
import Navbar from "@/components/Navbar";
import RoleGuard from "@/components/RoleGuard";
import { useAuth } from "@/hooks/useAuth";

export default function DashboardLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  const { fetchUser } = useAuth();

  useEffect(() => {
    fetchUser();
  }, [fetchUser]);

  return (
    <RoleGuard>
      <div className="min-h-screen bg-[#FEFCE8]">
        <Sidebar />
        <div className="ml-64">
          <Navbar />
          <main className="p-6">{children}</main>
        </div>
      </div>
    </RoleGuard>
  );
}
