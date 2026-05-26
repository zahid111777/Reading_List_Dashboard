"use client";
import { Star } from "lucide-react";

interface StarRatingProps {
  rating: number;
  maxRating?: number;
  onRate?: (rating: number) => void;
  size?: number;
}

export default function StarRating({
  rating,
  maxRating = 5,
  onRate,
  size = 16,
}: StarRatingProps) {
  return (
    <div className="flex items-center gap-0.5">
      {Array.from({ length: maxRating }, (_, i) => (
        <Star
          key={i}
          className={`${
            i < rating ? "fill-[#F59E0B] text-[#F59E0B]" : "text-gray-300"
          } ${onRate ? "cursor-pointer hover:text-[#F59E0B]" : ""}`}
          style={{ width: size, height: size }}
          onClick={() => onRate?.(i + 1)}
        />
      ))}
    </div>
  );
}
