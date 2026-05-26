"use client";

interface ReadingHeatmapProps {
  finishDates: string[];
}

export default function ReadingHeatmap({ finishDates }: ReadingHeatmapProps) {
  const dateSet = new Set(finishDates);
  const today = new Date();
  const weeks = 52;
  const days: { date: string; hasActivity: boolean; day: number }[] = [];

  for (let i = weeks * 7 - 1; i >= 0; i--) {
    const d = new Date(today);
    d.setDate(d.getDate() - i);
    const iso = d.toISOString().split("T")[0];
    days.push({
      date: iso,
      hasActivity: dateSet.has(iso),
      day: d.getDay(),
    });
  }

  const weekColumns: typeof days[] = [];
  for (let i = 0; i < days.length; i += 7) {
    weekColumns.push(days.slice(i, i + 7));
  }

  return (
    <div className="overflow-x-auto">
      <div className="flex gap-[3px] min-w-max">
        {weekColumns.map((week, wi) => (
          <div key={wi} className="flex flex-col gap-[3px]">
            {week.map((d, di) => (
              <div
                key={di}
                title={`${d.date}${d.hasActivity ? " - Finished a book!" : ""}`}
                className={`w-3 h-3 rounded-sm ${
                  d.hasActivity
                    ? "bg-[#8B4513]"
                    : "bg-gray-100"
                }`}
              />
            ))}
          </div>
        ))}
      </div>
      <div className="flex items-center gap-2 mt-2 text-xs text-gray-400">
        <span>Less</span>
        <div className="w-3 h-3 rounded-sm bg-gray-100" />
        <div className="w-3 h-3 rounded-sm bg-[#8B4513]/30" />
        <div className="w-3 h-3 rounded-sm bg-[#8B4513]/60" />
        <div className="w-3 h-3 rounded-sm bg-[#8B4513]" />
        <span>More</span>
      </div>
    </div>
  );
}
