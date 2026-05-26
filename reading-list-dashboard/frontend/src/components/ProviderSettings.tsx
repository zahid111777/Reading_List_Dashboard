"use client";
import { useState } from "react";
import api from "@/lib/api";

interface ProviderSettingsProps {
  onUpdate: () => void;
}

export default function ProviderSettings({ onUpdate }: ProviderSettingsProps) {
  const [provider, setProvider] = useState("groq");
  const [apiKey, setApiKey] = useState("");
  const [testing, setTesting] = useState(false);
  const [testResult, setTestResult] = useState<boolean | null>(null);

  const handleSave = async () => {
    await api.put("/settings/providers", { provider, api_key: apiKey });
    setApiKey("");
    onUpdate();
  };

  const handleTest = async () => {
    setTesting(true);
    try {
      const res = await api.post("/settings/providers/test", { provider });
      setTestResult(res.data.success);
    } catch {
      setTestResult(false);
    } finally {
      setTesting(false);
    }
  };

  return (
    <div className="space-y-4">
      <div>
        <label className="block text-sm font-medium text-gray-700 mb-1">Provider</label>
        <select
          value={provider}
          onChange={(e) => { setProvider(e.target.value); setTestResult(null); }}
          className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-[#8B4513]"
        >
          <option value="groq">Groq</option>
          <option value="openrouter">OpenRouter</option>
          <option value="openai">OpenAI</option>
          <option value="gemini">Gemini</option>
        </select>
      </div>

      <div>
        <label className="block text-sm font-medium text-gray-700 mb-1">API Key</label>
        <input
          type="password"
          value={apiKey}
          onChange={(e) => setApiKey(e.target.value)}
          className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-[#8B4513]"
          placeholder="Enter your API key..."
        />
      </div>

      <div className="flex gap-2">
        <button
          onClick={handleSave}
          disabled={!apiKey}
          className="px-4 py-2 bg-[#8B4513] text-white rounded-lg text-sm font-medium hover:bg-[#7A3C11] disabled:opacity-50"
        >
          Save Key
        </button>
        <button
          onClick={handleTest}
          disabled={testing}
          className="px-4 py-2 border border-gray-300 rounded-lg text-sm font-medium hover:bg-gray-50 disabled:opacity-50"
        >
          {testing ? "Testing..." : "Test Connection"}
        </button>
      </div>

      {testResult !== null && (
        <p className={`text-sm ${testResult ? "text-green-600" : "text-red-600"}`}>
          {testResult ? "Connection successful!" : "Connection failed. Check your API key."}
        </p>
      )}
    </div>
  );
}
