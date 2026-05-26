"use client";
import { useAuth } from "@/hooks/useAuth";
import { useRouter } from "next/navigation";
import { useEffect, ReactNode } from "react";

export default function RoleGuard({
  children,
  requiredRole = "user",
}: {
  children: ReactNode;
  requiredRole?: string;
}) {
  const { user, loading } = useAuth();
  const router = useRouter();

  useEffect(() => {
    if (!loading && !user) {
      router.push("/login");
    }
    if (!loading && user && requiredRole === "admin" && user.role !== "admin") {
      router.push("/dashboard");
    }
  }, [user, loading, router, requiredRole]);

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-[#FEFCE8]">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-[#8B4513]"></div>
      </div>
    );
  }

  if (!user) return null;
  if (requiredRole === "admin" && user.role !== "admin") return null;

  return <>{children}</>;
}
