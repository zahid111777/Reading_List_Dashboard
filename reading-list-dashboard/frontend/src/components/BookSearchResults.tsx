"use client";

interface SearchResult {
  open_library_id: string;
  title: string;
  author: string | null;
  first_publish_year: number | null;
  number_of_pages: number | null;
  isbn: string | null;
  cover_url: string | null;
}

interface Props {
  results: SearchResult[];
  onAdd: (result: SearchResult) => void;
  addingId: string | null;
}

export default function BookSearchResults({ results, onAdd, addingId }: Props) {
  if (!results.length) return null;

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mt-4">
      {results.map((r) => (
        <div
          key={r.open_library_id}
          className="flex gap-4 p-4 bg-white rounded-lg shadow-sm border border-gray-100 hover:shadow-md transition-shadow"
        >
          <div className="w-16 h-24 flex-shrink-0 rounded overflow-hidden bg-gray-100">
            {r.cover_url ? (
              <img
                src={r.cover_url}
                alt={r.title}
                className="w-full h-full object-cover"
              />
            ) : (
              <div className="w-full h-full flex items-center justify-center text-gray-400 text-xs">
                No Cover
              </div>
            )}
          </div>
          <div className="flex-1 min-w-0">
            <h3
              className="font-medium text-[#1E293B] truncate"
              style={{ fontFamily: "Georgia, serif" }}
            >
              {r.title}
            </h3>
            <p className="text-sm text-gray-500">{r.author || "Unknown"}</p>
            <div className="flex gap-3 mt-1 text-xs text-gray-400">
              {r.first_publish_year && <span>{r.first_publish_year}</span>}
              {r.number_of_pages && <span>{r.number_of_pages} pages</span>}
            </div>
            <button
              onClick={() => onAdd(r)}
              disabled={addingId === r.open_library_id}
              className="mt-2 px-3 py-1.5 bg-[#8B4513] text-white text-xs rounded-md hover:bg-[#7A3C11] disabled:opacity-50 transition-colors"
            >
              {addingId === r.open_library_id ? "Adding..." : "Add to Library"}
            </button>
          </div>
        </div>
      ))}
    </div>
  );
}
