"use client";
import ReadingStatusBadge from "./ReadingStatusBadge";
import StarRating from "./StarRating";
import { Book, ReadingLog } from "@/hooks/useBooks";

interface BookCardProps {
  book: Book;
  log?: ReadingLog;
  onClick?: () => void;
}

export default function BookCard({ book, log, onClick }: BookCardProps) {
  return (
    <div
      onClick={onClick}
      className="bg-white rounded-lg shadow-sm border border-gray-100 overflow-hidden hover:shadow-md transition-shadow cursor-pointer group"
    >
      <div className="aspect-[2/3] bg-gray-100 relative overflow-hidden">
        {book.cover_url ? (
          <img
            src={book.cover_url}
            alt={book.title}
            className="w-full h-full object-cover group-hover:scale-105 transition-transform"
          />
        ) : (
          <div className="w-full h-full flex items-center justify-center bg-gradient-to-br from-[#8B4513]/10 to-[#F59E0B]/10">
            <div className="text-center p-4">
              <div className="text-3xl mb-2">📖</div>
              <p
                className="text-xs text-[#8B4513] font-medium"
                style={{ fontFamily: "Georgia, serif" }}
              >
                {book.title}
              </p>
            </div>
          </div>
        )}
      </div>
      <div className="p-3">
        <h3
          className="font-medium text-[#1E293B] text-sm truncate"
          style={{ fontFamily: "Georgia, serif" }}
        >
          {book.title}
        </h3>
        <p className="text-xs text-gray-500 truncate">{book.author}</p>
        <div className="flex items-center justify-between mt-2">
          {log && <ReadingStatusBadge status={log.status} />}
          {log?.rating && <StarRating rating={log.rating} size={12} />}
        </div>
      </div>
    </div>
  );
}
