"use client";
import { useEffect, useState } from "react";
import ProviderStatus from "@/components/ProviderStatus";
import ProviderSettings from "@/components/ProviderSettings";
import api from "@/lib/api";
import { useAuth } from "@/hooks/useAuth";

export default function SettingsPage() {
  const { user } = useAuth();
  const [providers, setProviders] = useState({
    groq: false,
    openrouter: false,
    openai: false,
    gemini: false,
    active_provider: null as string | null,
  });
  const [loading, setLoading] = useState(true);

  const fetchProviders = async () => {
    try {
      const res = await api.get("/settings/providers");
      setProviders(res.data);
    } catch (err) {
      console.error("Failed to fetch providers", err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchProviders();
  }, []);

  if (loading) {
    return (
      <div className="flex items-center justify-center py-20">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-[#8B4513]"></div>
      </div>
    );
  }

  return (
    <div className="max-w-3xl mx-auto space-y-8">
      <h1 className="text-2xl font-bold text-[#1E293B]">Settings</h1>

      {/* Profile Info */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-100 p-6">
        <h2 className="text-lg font-semibold text-[#1E293B] mb-4">Profile</h2>
        <div className="space-y-3">
          <div className="flex items-center gap-4">
            <div className="w-14 h-14 rounded-full bg-[#8B4513] flex items-center justify-center text-white text-xl font-bold">
              {user?.full_name?.charAt(0) || "U"}
            </div>
            <div>
              <p className="font-medium text-[#1E293B]">{user?.full_name}</p>
              <p className="text-sm text-gray-500">{user?.email}</p>
              <p className="text-xs text-gray-400 mt-0.5 capitalize">Role: {user?.role}</p>
            </div>
          </div>
        </div>
      </div>

      {/* AI Provider Status */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-100 p-6">
        <h2 className="text-lg font-semibold text-[#1E293B] mb-4">AI Provider Status</h2>
        <ProviderStatus providers={providers} />
      </div>

      {/* Update API Keys */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-100 p-6">
        <h2 className="text-lg font-semibold text-[#1E293B] mb-4">Update API Keys</h2>
        <p className="text-sm text-gray-500 mb-4">
          API keys are encrypted before storage. The fallback chain is: Groq → OpenRouter → Gemini → OpenAI.
        </p>
        <ProviderSettings onUpdate={fetchProviders} />
      </div>
    </div>
  );
}
