"use client";
import { useState } from "react";

const MOOD_PRESETS = [
  { label: "Adventurous", emoji: "🗺️" },
  { label: "Cozy", emoji: "☕" },
  { label: "Educational", emoji: "🎓" },
  { label: "Funny", emoji: "😂" },
  { label: "Inspiring", emoji: "✨" },
];

interface MoodSelectorProps {
  onSelect: (mood: string) => void;
  loading?: boolean;
}

export default function MoodSelector({ onSelect, loading }: MoodSelectorProps) {
  const [custom, setCustom] = useState("");

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap gap-2">
        {MOOD_PRESETS.map((m) => (
          <button
            key={m.label}
            onClick={() => onSelect(m.label.toLowerCase())}
            disabled={loading}
            className="px-4 py-2 bg-white border border-gray-200 rounded-full text-sm hover:bg-[#8B4513] hover:text-white hover:border-[#8B4513] transition-colors disabled:opacity-50"
          >
            {m.emoji} {m.label}
          </button>
        ))}
      </div>
      <div className="flex gap-2">
        <input
          type="text"
          value={custom}
          onChange={(e) => setCustom(e.target.value)}
          placeholder="Or describe your mood..."
          className="flex-1 border border-gray-300 rounded-lg px-4 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-[#8B4513]"
        />
        <button
          onClick={() => {
            if (custom.trim()) onSelect(custom.trim());
          }}
          disabled={loading || !custom.trim()}
          className="px-6 py-2.5 bg-[#8B4513] text-white rounded-lg text-sm font-medium hover:bg-[#7A3C11] disabled:opacity-50 transition-colors"
        >
          {loading ? "Thinking..." : "Get Recs"}
        </button>
      </div>
    </div>
  );
}
