"use client";

interface RecommendationCardProps {
  title: string;
  author: string;
  description: string;
  reason: string;
}

export default function RecommendationCard({
  title,
  author,
  description,
  reason,
}: RecommendationCardProps) {
  return (
    <div className="bg-white rounded-lg shadow-sm border border-gray-100 p-5 hover:shadow-md transition-shadow">
      <h3
        className="font-bold text-[#1E293B] text-lg"
        style={{ fontFamily: "Georgia, serif" }}
      >
        {title}
      </h3>
      <p className="text-sm text-gray-500 mb-2">{author}</p>
      <p className="text-sm text-gray-700 mb-3">{description}</p>
      <div className="bg-[#FEFCE8] rounded-lg p-3 border border-[#F59E0B]/20">
        <p className="text-xs text-[#8B4513]">
          <span className="font-medium">Why this book?</span> {reason}
        </p>
      </div>
    </div>
  );
}
