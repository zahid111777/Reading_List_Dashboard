"use client";
import { CheckCircle2, XCircle } from "lucide-react";

interface ProviderStatusProps {
  providers: {
    groq: boolean;
    openrouter: boolean;
    openai: boolean;
    gemini: boolean;
    active_provider: string | null;
  };
}

export default function ProviderStatus({ providers }: ProviderStatusProps) {
  const items = [
    { name: "Groq", key: "groq" as const },
    { name: "OpenRouter", key: "openrouter" as const },
    { name: "OpenAI", key: "openai" as const },
    { name: "Gemini", key: "gemini" as const },
  ];

  return (
    <div className="space-y-3">
      {items.map((item) => (
        <div
          key={item.key}
          className={`flex items-center justify-between p-3 rounded-lg border ${
            providers.active_provider === item.key
              ? "border-[#8B4513] bg-[#8B4513]/5"
              : "border-gray-200"
          }`}
        >
          <div className="flex items-center gap-2">
            {providers[item.key] ? (
              <CheckCircle2 className="w-4 h-4 text-green-500" />
            ) : (
              <XCircle className="w-4 h-4 text-gray-300" />
            )}
            <span className="text-sm font-medium">{item.name}</span>
          </div>
          {providers.active_provider === item.key && (
            <span className="text-xs bg-[#8B4513] text-white px-2 py-0.5 rounded-full">
              Active
            </span>
          )}
        </div>
      ))}
    </div>
  );
}
