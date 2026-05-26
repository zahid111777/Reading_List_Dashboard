"use client";
import { useState, useEffect } from "react";
import WrappedCard from "@/components/WrappedCard";
import api from "@/lib/api";
import { Download } from "lucide-react";

export default function WrappedPage() {
  const [year] = useState(new Date().getFullYear());
  const [wrapped, setWrapped] = useState<any>(null);
  const [loading, setLoading] = useState(false);
  const [downloading, setDownloading] = useState(false);

  const generateWrapped = async () => {
    setLoading(true);
    try {
      const res = await api.post(`/insights/wrapped/${year}`);
      setWrapped(res.data);
    } catch (err) {
      console.error("Wrapped generation failed", err);
    } finally {
      setLoading(false);
    }
  };

  const downloadPDF = async () => {
    setDownloading(true);
    try {
      const res = await api.get(`/export/wrapped/${year}`, { responseType: "blob" });
      const url = window.URL.createObjectURL(new Blob([res.data]));
      const link = document.createElement("a");
      link.href = url;
      link.download = `reading_wrapped_${year}.pdf`;
      link.click();
      window.URL.revokeObjectURL(url);
    } catch {
      console.error("PDF download failed");
    } finally {
      setDownloading(false);
    }
  };

  const wrappedCards = wrapped
    ? [
        { title: "Books Read", value: String(wrapped.stats.finished || 0), emoji: "📚", color: "#8B4513" },
        { title: "Pages Devoured", value: String(wrapped.stats.total_pages_read || 0), emoji: "📄", color: "#3B82F6" },
        { title: "Average Rating", value: String(wrapped.stats.avg_rating || 0), emoji: "⭐", color: "#F59E0B" },
        { title: "Reading Streak", value: `${wrapped.stats.current_streak_weeks || 0} weeks`, emoji: "🔥", color: "#EF4444" },
      ]
    : [];

  return (
    <div className="max-w-2xl mx-auto space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold text-[#1E293B]">
          {year} Reading Wrapped
        </h1>
        {wrapped && (
          <button
            onClick={downloadPDF}
            disabled={downloading}
            className="flex items-center gap-2 px-4 py-2 bg-[#8B4513] text-white rounded-lg text-sm font-medium hover:bg-[#7A3C11] disabled:opacity-50 transition-colors"
          >
            <Download className="w-4 h-4" />
            {downloading ? "Generating..." : "Download PDF"}
          </button>
        )}
      </div>

      {!wrapped && !loading && (
        <div className="text-center py-16">
          <p className="text-5xl mb-4">🎁</p>
          <h2 className="text-xl font-bold text-[#1E293B] mb-2">
            Ready for your Reading Wrapped?
          </h2>
          <p className="text-gray-500 mb-6">
            See your {year} reading stats come alive with AI-powered insights!
          </p>
          <button
            onClick={generateWrapped}
            className="px-8 py-3 bg-gradient-to-r from-[#8B4513] to-[#F59E0B] text-white rounded-full text-lg font-medium hover:shadow-lg transition-shadow"
          >
            Generate My Wrapped
          </button>
        </div>
      )}

      {loading && (
        <div className="flex items-center justify-center h-64">
          <div className="text-center">
            <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-[#8B4513] mx-auto mb-4"></div>
            <p className="text-sm text-gray-500">Creating your personalized reading story...</p>
          </div>
        </div>
      )}

      {wrapped && !loading && (
        <WrappedCard cards={wrappedCards} narrative={wrapped.narrative} />
      )}
    </div>
  );
}
