"use client";
import { useEffect } from "react";
import { useAnalytics } from "@/hooks/useAnalytics";
import PagesReadChart from "@/components/PagesReadChart";
import SpeedTrendChart from "@/components/SpeedTrendChart";
import GenreDiversityChart from "@/components/GenreDiversityChart";
import AuthorDiversityCard from "@/components/AuthorDiversityCard";
import RatingDistributionChart from "@/components/RatingDistributionChart";

export default function AnalyticsPage() {
  const { monthly, diversity, speed, ratings, loading, fetchAll } = useAnalytics();

  useEffect(() => {
    fetchAll();
  }, [fetchAll]);

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-[#8B4513]"></div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-[#1E293B]">Reading Analytics</h1>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Pages Read */}
        <div className="bg-white rounded-lg shadow-sm border border-gray-100 p-6">
          <h2 className="text-lg font-semibold text-[#1E293B] mb-4">Pages Read Per Month</h2>
          <PagesReadChart months={monthly?.months || []} pages={monthly?.pages_per_month || []} />
        </div>

        {/* Speed Trend */}
        <div className="bg-white rounded-lg shadow-sm border border-gray-100 p-6">
          <h2 className="text-lg font-semibold text-[#1E293B] mb-4">
            Reading Speed Trend
            {speed?.speed_trend && (
              <span className={`ml-2 text-sm font-normal ${
                speed.speed_trend === "increasing" ? "text-green-500" : speed.speed_trend === "decreasing" ? "text-red-500" : "text-gray-400"
              }`}>
                ({speed.speed_trend})
              </span>
            )}
          </h2>
          <SpeedTrendChart data={speed?.books_with_speed || []} />
        </div>

        {/* Genre Diversity */}
        <div className="bg-white rounded-lg shadow-sm border border-gray-100 p-6">
          <h2 className="text-lg font-semibold text-[#1E293B] mb-4">Genre Diversity</h2>
          <GenreDiversityChart
            data={diversity?.genre_distribution || {}}
            score={diversity?.genre_diversity_score || 0}
          />
        </div>

        {/* Rating Distribution */}
        <div className="bg-white rounded-lg shadow-sm border border-gray-100 p-6">
          <h2 className="text-lg font-semibold text-[#1E293B] mb-4">Rating Distribution</h2>
          <RatingDistributionChart distribution={ratings?.distribution || {}} />
        </div>

        {/* Author Diversity */}
        <div className="bg-white rounded-lg shadow-sm border border-gray-100 p-6 lg:col-span-2">
          <h2 className="text-lg font-semibold text-[#1E293B] mb-4">Author Diversity</h2>
          <AuthorDiversityCard
            genderBalance={diversity?.author_gender_balance || {}}
            nationalityDiversity={diversity?.author_nationality_diversity || 0}
            uniqueNationalities={diversity?.unique_nationalities || []}
          />
        </div>

        {/* Speed Records */}
        {speed?.fastest_book && (
          <div className="bg-white rounded-lg shadow-sm border border-gray-100 p-6 lg:col-span-2">
            <h2 className="text-lg font-semibold text-[#1E293B] mb-4">Speed Records</h2>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div className="p-4 bg-green-50 rounded-lg border border-green-200">
                <p className="text-xs text-green-600 font-medium mb-1">Fastest Read</p>
                <p className="font-bold text-[#1E293B]" style={{ fontFamily: "Georgia, serif" }}>
                  {speed.fastest_book.title}
                </p>
                <p className="text-sm text-gray-500">{speed.fastest_book.pages_per_day} pages/day</p>
              </div>
              {speed.slowest_book && (
                <div className="p-4 bg-orange-50 rounded-lg border border-orange-200">
                  <p className="text-xs text-orange-600 font-medium mb-1">Slowest Read</p>
                  <p className="font-bold text-[#1E293B]" style={{ fontFamily: "Georgia, serif" }}>
                    {speed.slowest_book.title}
                  </p>
                  <p className="text-sm text-gray-500">{speed.slowest_book.pages_per_day} pages/day</p>
                </div>
              )}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
