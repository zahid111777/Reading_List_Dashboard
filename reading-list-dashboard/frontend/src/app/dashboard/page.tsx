"use client";
import { useEffect, useState } from "react";
import { useAnalytics } from "@/hooks/useAnalytics";
import AnnualGoalRing from "@/components/AnnualGoalRing";
import ReadingHeatmap from "@/components/ReadingHeatmap";
import api from "@/lib/api";
import { BookOpen, FileText, Star, Flame } from "lucide-react";

export default function DashboardPage() {
  const { overview, currentlyReading, loading, fetchAll } = useAnalytics();
  const [goal, setGoal] = useState<any>(null);
  const [finishDates, setFinishDates] = useState<string[]>([]);

  useEffect(() => {
    fetchAll();
    api.get("/goals/projection").then((r) => setGoal(r.data)).catch(() => {});
    api.get("/logs?status=finished").then((r) => {
      const dates = r.data
        .filter((l: any) => l.finish_date)
        .map((l: any) => l.finish_date);
      setFinishDates(dates);
    }).catch(() => {});
  }, [fetchAll]);

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-[#8B4513]"></div>
      </div>
    );
  }

  const stats = [
    { label: "Books This Year", value: overview?.books_this_year || 0, icon: BookOpen, color: "text-[#8B4513]" },
    { label: "Pages This Year", value: (overview?.pages_this_year || 0).toLocaleString(), icon: FileText, color: "text-[#3B82F6]" },
    { label: "Avg Rating", value: overview?.avg_rating || 0, icon: Star, color: "text-[#F59E0B]" },
    { label: "Streak", value: `${overview?.current_streak_weeks || 0}w`, icon: Flame, color: "text-[#EF4444]" },
  ];

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-[#1E293B]">Reading Overview</h1>

      {/* Quick Stats */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
        {stats.map((s) => (
          <div key={s.label} className="bg-white rounded-lg shadow-sm border border-gray-100 p-5">
            <div className="flex items-center gap-3">
              <s.icon className={`w-5 h-5 ${s.color}`} />
              <div>
                <p className="text-2xl font-bold text-[#1E293B]">{s.value}</p>
                <p className="text-xs text-gray-500">{s.label}</p>
              </div>
            </div>
          </div>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Goal Ring */}
        <div className="bg-white rounded-lg shadow-sm border border-gray-100 p-6">
          <h2 className="text-lg font-semibold text-[#1E293B] mb-4">Annual Goal</h2>
          {goal ? (
            <AnnualGoalRing
              completed={goal.books_completed}
              target={goal.target_books}
              projected={goal.projected_total}
            />
          ) : (
            <p className="text-sm text-gray-400">Set your annual goal in Settings</p>
          )}
        </div>

        {/* Currently Reading */}
        <div className="lg:col-span-2 bg-white rounded-lg shadow-sm border border-gray-100 p-6">
          <h2 className="text-lg font-semibold text-[#1E293B] mb-4">Currently Reading</h2>
          {currentlyReading?.length > 0 ? (
            <div className="space-y-4">
              {currentlyReading.map((book: any) => (
                <div key={book.book_id} className="flex items-center gap-4 p-3 bg-gray-50 rounded-lg">
                  <div className="w-12 h-16 bg-gray-200 rounded overflow-hidden flex-shrink-0">
                    {book.cover_url ? (
                      <img src={book.cover_url} alt={book.title} className="w-full h-full object-cover" />
                    ) : (
                      <div className="w-full h-full flex items-center justify-center text-xs">📖</div>
                    )}
                  </div>
                  <div className="flex-1">
                    <h3 className="font-medium text-sm" style={{ fontFamily: "Georgia, serif" }}>
                      {book.title}
                    </h3>
                    <p className="text-xs text-gray-500">{book.author}</p>
                    <div className="flex gap-4 mt-1 text-xs text-gray-400">
                      <span>Day {book.days_reading}</span>
                      {book.eta_days && <span>~{book.eta_days} days left</span>}
                    </div>
                  </div>
                  {book.total_pages && (
                    <div className="text-right">
                      <p className="text-sm font-medium text-[#8B4513]">
                        {Math.round((book.estimated_pages_read / book.total_pages) * 100)}%
                      </p>
                      <p className="text-xs text-gray-400">
                        {book.estimated_pages_read}/{book.total_pages}
                      </p>
                    </div>
                  )}
                </div>
              ))}
            </div>
          ) : (
            <p className="text-sm text-gray-400">No books currently being read</p>
          )}
        </div>
      </div>

      {/* Heatmap */}
      <div className="bg-white rounded-lg shadow-sm border border-gray-100 p-6">
        <h2 className="text-lg font-semibold text-[#1E293B] mb-4">Reading Activity</h2>
        <ReadingHeatmap finishDates={finishDates} />
      </div>
    </div>
  );
}
