export default function ReadingStatusBadge({ status }: { status: string }) {
  const colors: Record<string, string> = {
    finished: "bg-green-100 text-green-700 border-green-200",
    currently_reading: "bg-blue-100 text-blue-700 border-blue-200",
    want_to_read: "bg-gray-100 text-gray-600 border-gray-200",
    abandoned: "bg-red-100 text-red-600 border-red-200",
  };

  const labels: Record<string, string> = {
    finished: "Finished",
    currently_reading: "Reading",
    want_to_read: "Want to Read",
    abandoned: "Abandoned",
  };

  return (
    <span
      className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium border ${
        colors[status] || colors.want_to_read
      }`}
    >
      {labels[status] || status}
    </span>
  );
}
