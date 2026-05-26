"use client";
import { useState } from "react";
import { Search } from "lucide-react";

interface BookSearchBarProps {
  onSearch: (query: string) => void;
  loading?: boolean;
}

export default function BookSearchBar({ onSearch, loading }: BookSearchBarProps) {
  const [query, setQuery] = useState("");

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (query.trim()) onSearch(query.trim());
  };

  return (
    <form onSubmit={handleSubmit} className="flex gap-2">
      <div className="relative flex-1">
        <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-400" />
        <input
          type="text"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Search books on Open Library..."
          className="w-full pl-10 pr-4 py-2.5 border border-gray-300 rounded-lg bg-white focus:outline-none focus:ring-2 focus:ring-[#8B4513] focus:border-transparent text-sm"
        />
      </div>
      <button
        type="submit"
        disabled={loading || !query.trim()}
        className="px-6 py-2.5 bg-[#8B4513] text-white rounded-lg text-sm font-medium hover:bg-[#7A3C11] disabled:opacity-50 transition-colors"
      >
        {loading ? "Searching..." : "Search"}
      </button>
    </form>
  );
}
