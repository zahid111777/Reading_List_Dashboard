"use client";
import { useEffect, useState } from "react";
import { useBooks, useLogs, Book, ReadingLog } from "@/hooks/useBooks";
import BookCard from "@/components/BookCard";
import ReadingLogForm from "@/components/ReadingLogForm";

const TABS = ["All", "Want to Read", "Currently Reading", "Finished", "Abandoned"];
const STATUS_MAP: Record<string, string> = {
  "All": "",
  "Want to Read": "want_to_read",
  "Currently Reading": "currently_reading",
  "Finished": "finished",
  "Abandoned": "abandoned",
};

export default function LibraryPage() {
  const { books, loading: booksLoading } = useBooks();
  const { logs, loading: logsLoading, createLog, updateLog, fetchLogs } = useLogs();
  const [activeTab, setActiveTab] = useState("All");
  const [sortBy, setSortBy] = useState("recent");
  const [selectedBook, setSelectedBook] = useState<Book | null>(null);
  const [selectedLog, setSelectedLog] = useState<ReadingLog | null>(null);

  const logsByBook = logs.reduce((acc, log) => {
    acc[log.book_id] = log;
    return acc;
  }, {} as Record<number, ReadingLog>);

  const filteredBooks = books.filter((book) => {
    if (activeTab === "All") return true;
    const status = STATUS_MAP[activeTab];
    const log = logsByBook[book.id];
    return log?.status === status;
  });

  const sortedBooks = [...filteredBooks].sort((a, b) => {
    switch (sortBy) {
      case "title": return a.title.localeCompare(b.title);
      case "author": return a.author.localeCompare(b.author);
      case "rating": return (logsByBook[b.id]?.rating || 0) - (logsByBook[a.id]?.rating || 0);
      case "year": return (b.published_year || 0) - (a.published_year || 0);
      default: return new Date(b.created_at).getTime() - new Date(a.created_at).getTime();
    }
  });

  const handleLogSubmit = async (data: any) => {
    if (selectedLog) {
      await updateLog(selectedLog.id, data);
    } else if (selectedBook) {
      await createLog({ book_id: selectedBook.id, ...data });
    }
    setSelectedBook(null);
    setSelectedLog(null);
    fetchLogs();
  };

  if (booksLoading || logsLoading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-[#8B4513]"></div>
      </div>
    );
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold text-[#1E293B]">My Library</h1>
        <select
          value={sortBy}
          onChange={(e) => setSortBy(e.target.value)}
          className="border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-[#8B4513]"
        >
          <option value="recent">Recently Added</option>
          <option value="title">Title</option>
          <option value="author">Author</option>
          <option value="rating">Rating</option>
          <option value="year">Publish Year</option>
        </select>
      </div>

      {/* Filter Tabs */}
      <div className="flex gap-2 overflow-x-auto pb-2">
        {TABS.map((tab) => (
          <button
            key={tab}
            onClick={() => setActiveTab(tab)}
            className={`px-4 py-2 rounded-full text-sm font-medium whitespace-nowrap transition-colors ${
              activeTab === tab
                ? "bg-[#8B4513] text-white"
                : "bg-white text-gray-600 border border-gray-200 hover:bg-gray-50"
            }`}
          >
            {tab}
          </button>
        ))}
      </div>

      {/* Book Grid */}
      {sortedBooks.length > 0 ? (
        <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 xl:grid-cols-6 gap-4">
          {sortedBooks.map((book) => (
            <BookCard
              key={book.id}
              book={book}
              log={logsByBook[book.id]}
              onClick={() => {
                setSelectedBook(book);
                setSelectedLog(logsByBook[book.id] || null);
              }}
            />
          ))}
        </div>
      ) : (
        <div className="text-center py-16 text-gray-400">
          <p className="text-lg mb-2">No books found</p>
          <p className="text-sm">Add some books to get started!</p>
        </div>
      )}

      {/* Log Form Modal */}
      {selectedBook && (
        <ReadingLogForm
          bookTitle={selectedBook.title}
          initialData={
            selectedLog
              ? {
                  status: selectedLog.status,
                  start_date: selectedLog.start_date || "",
                  finish_date: selectedLog.finish_date || "",
                  rating: selectedLog.rating || 0,
                  review: selectedLog.review || "",
                }
              : undefined
          }
          onSubmit={handleLogSubmit}
          onClose={() => {
            setSelectedBook(null);
            setSelectedLog(null);
          }}
        />
      )}
    </div>
  );
}
