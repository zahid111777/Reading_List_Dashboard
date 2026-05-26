"use client";
import { useState } from "react";
import BookSearchBar from "@/components/BookSearchBar";
import BookSearchResults from "@/components/BookSearchResults";
import api from "@/lib/api";

export default function AddBookPage() {
  const [results, setResults] = useState<any[]>([]);
  const [searching, setSearching] = useState(false);
  const [addingId, setAddingId] = useState<string | null>(null);
  const [showManual, setShowManual] = useState(false);
  const [message, setMessage] = useState("");

  // Manual form
  const [title, setTitle] = useState("");
  const [author, setAuthor] = useState("");
  const [genre, setGenre] = useState("");
  const [pages, setPages] = useState("");
  const [year, setYear] = useState("");
  const [status, setStatus] = useState("want_to_read");

  const handleSearch = async (query: string) => {
    setSearching(true);
    setMessage("");
    try {
      const res = await api.get(`/search/books?q=${encodeURIComponent(query)}`);
      setResults(res.data.results || []);
      if (!res.data.results?.length) setMessage("No results found. Try a different search or add manually.");
    } catch {
      setMessage("Book search temporarily unavailable. Use manual entry.");
      setShowManual(true);
    } finally {
      setSearching(false);
    }
  };

  const handleAdd = async (result: any) => {
    setAddingId(result.open_library_id);
    try {
      const bookData = {
        open_library_id: result.open_library_id,
        title: result.title,
        author: result.author || "Unknown",
        total_pages: result.number_of_pages,
        published_year: result.first_publish_year,
        isbn: result.isbn,
        cover_url: result.cover_url,
      };
      const book = await api.post("/books", bookData);
      await api.post("/logs", { book_id: book.data.id, status: "want_to_read" });
      setMessage(`"${result.title}" added to your library!`);
    } catch (err: any) {
      setMessage(err.response?.data?.detail || "Failed to add book");
    } finally {
      setAddingId(null);
    }
  };

  const handleManualSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    try {
      const book = await api.post("/books", {
        title,
        author,
        genre: genre || null,
        total_pages: pages ? parseInt(pages) : null,
        published_year: year ? parseInt(year) : null,
      });
      await api.post("/logs", { book_id: book.data.id, status });
      setMessage(`"${title}" added to your library!`);
      setTitle(""); setAuthor(""); setGenre(""); setPages(""); setYear("");
    } catch (err: any) {
      setMessage(err.response?.data?.detail || "Failed to add book");
    }
  };

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold text-[#1E293B]">Add a Book</h1>
        <button
          onClick={() => setShowManual(!showManual)}
          className="text-sm text-[#8B4513] hover:underline"
        >
          {showManual ? "Search instead" : "Add manually"}
        </button>
      </div>

      {message && (
        <div className={`p-3 rounded-lg text-sm ${
          message.includes("added") ? "bg-green-50 text-green-700 border border-green-200" : "bg-yellow-50 text-yellow-700 border border-yellow-200"
        }`}>
          {message}
        </div>
      )}

      {!showManual ? (
        <>
          <BookSearchBar onSearch={handleSearch} loading={searching} />
          <BookSearchResults results={results} onAdd={handleAdd} addingId={addingId} />
        </>
      ) : (
        <div className="bg-white rounded-lg shadow-sm border border-gray-100 p-6">
          <h2 className="text-lg font-semibold text-[#1E293B] mb-4">Manual Entry</h2>
          <form onSubmit={handleManualSubmit} className="space-y-4">
            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Title *</label>
                <input type="text" value={title} onChange={(e) => setTitle(e.target.value)} required
                  className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-[#8B4513]" />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Author *</label>
                <input type="text" value={author} onChange={(e) => setAuthor(e.target.value)} required
                  className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-[#8B4513]" />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Genre</label>
                <input type="text" value={genre} onChange={(e) => setGenre(e.target.value)}
                  className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-[#8B4513]" />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Pages</label>
                <input type="number" value={pages} onChange={(e) => setPages(e.target.value)}
                  className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-[#8B4513]" />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Published Year</label>
                <input type="number" value={year} onChange={(e) => setYear(e.target.value)}
                  className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-[#8B4513]" />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Initial Status</label>
                <select value={status} onChange={(e) => setStatus(e.target.value)}
                  className="w-full border border-gray-300 rounded-lg px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-[#8B4513]">
                  <option value="want_to_read">Want to Read</option>
                  <option value="currently_reading">Currently Reading</option>
                </select>
              </div>
            </div>
            <button type="submit"
              className="px-6 py-2.5 bg-[#8B4513] text-white rounded-lg text-sm font-medium hover:bg-[#7A3C11] transition-colors">
              Add Book
            </button>
          </form>
        </div>
      )}
    </div>
  );
}
