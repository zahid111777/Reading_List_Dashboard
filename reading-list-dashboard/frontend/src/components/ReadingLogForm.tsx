"use client";
import { useState } from "react";
import StarRating from "./StarRating";

interface ReadingLogFormProps {
  bookTitle: string;
  initialData?: {
    status: string;
    start_date: string;
    finish_date: string;
    rating: number;
    review: string;
  };
  onSubmit: (data: any) => void;
  onClose: () => void;
}

export default function ReadingLogForm({
  bookTitle,
  initialData,
  onSubmit,
  onClose,
}: ReadingLogFormProps) {
  const [status, setStatus] = useState(initialData?.status || "want_to_read");
  const [startDate, setStartDate] = useState(initialData?.start_date || "");
  const [finishDate, setFinishDate] = useState(initialData?.finish_date || "");
  const [rating, setRating] = useState(initialData?.rating || 0);
  const [review, setReview] = useState(initialData?.review || "");

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    onSubmit({
      status,
      start_date: startDate || null,
      finish_date: finishDate || null,
      rating: rating || null,
      review: review || null,
    });
  };

  return (
    <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4">
      <div className="bg-white rounded-xl max-w-md w-full p-6">
        <h2
          className="text-lg font-bold text-[#1E293B] mb-4"
          style={{ fontFamily: "Georgia, serif" }}
        >
          {bookTitle}
        </h2>

        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Status
            </label>
            <select
              value={status}
              onChange={(e) => setStatus(e.target.value)}
              className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-[#8B4513]"
            >
              <option value="want_to_read">Want to Read</option>
              <option value="currently_reading">Currently Reading</option>
              <option value="finished">Finished</option>
              <option value="abandoned">Abandoned</option>
            </select>
          </div>

          <div className="grid grid-cols-2 gap-3">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Start Date
              </label>
              <input
                type="date"
                value={startDate}
                onChange={(e) => setStartDate(e.target.value)}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-[#8B4513]"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Finish Date
              </label>
              <input
                type="date"
                value={finishDate}
                onChange={(e) => setFinishDate(e.target.value)}
                className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-[#8B4513]"
              />
            </div>
          </div>

          {(status === "finished" || status === "abandoned") && (
            <>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Rating
                </label>
                <StarRating rating={rating} onRate={setRating} size={24} />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Review
                </label>
                <textarea
                  value={review}
                  onChange={(e) => setReview(e.target.value)}
                  rows={3}
                  className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-[#8B4513]"
                  placeholder="Write your thoughts..."
                />
              </div>
            </>
          )}

          <div className="flex gap-3 pt-2">
            <button
              type="submit"
              className="flex-1 bg-[#8B4513] text-white py-2.5 rounded-lg text-sm font-medium hover:bg-[#7A3C11] transition-colors"
            >
              Save
            </button>
            <button
              type="button"
              onClick={onClose}
              className="flex-1 border border-gray-300 py-2.5 rounded-lg text-sm font-medium hover:bg-gray-50 transition-colors"
            >
              Cancel
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
