"use client";

interface AuthorDiversityCardProps {
  genderBalance: Record<string, number>;
  nationalityDiversity: number;
  uniqueNationalities: string[];
}

export default function AuthorDiversityCard({
  genderBalance,
  nationalityDiversity,
  uniqueNationalities,
}: AuthorDiversityCardProps) {
  const genderColors: Record<string, string> = {
    male: "bg-blue-500",
    female: "bg-pink-500",
    non_binary: "bg-purple-500",
    unknown: "bg-gray-400",
  };

  return (
    <div className="space-y-4">
      <div>
        <h4 className="text-sm font-medium text-gray-700 mb-2">Author Gender Balance</h4>
        <div className="flex h-4 rounded-full overflow-hidden">
          {Object.entries(genderBalance).map(([gender, pct]) => (
            <div
              key={gender}
              className={`${genderColors[gender] || "bg-gray-300"}`}
              style={{ width: `${pct}%` }}
              title={`${gender}: ${pct}%`}
            />
          ))}
        </div>
        <div className="flex flex-wrap gap-3 mt-2">
          {Object.entries(genderBalance).map(([gender, pct]) => (
            <span key={gender} className="text-xs text-gray-500">
              <span
                className={`inline-block w-2 h-2 rounded-full ${
                  genderColors[gender] || "bg-gray-300"
                } mr-1`}
              />
              {gender}: {pct}%
            </span>
          ))}
        </div>
      </div>

      <div>
        <h4 className="text-sm font-medium text-gray-700 mb-1">
          Nationality Diversity: {nationalityDiversity}%
        </h4>
        {uniqueNationalities.length > 0 ? (
          <div className="flex flex-wrap gap-1">
            {uniqueNationalities.map((n) => (
              <span
                key={n}
                className="px-2 py-0.5 bg-[#8B4513]/10 text-[#8B4513] rounded text-xs"
              >
                {n}
              </span>
            ))}
          </div>
        ) : (
          <p className="text-xs text-gray-400">
            Add nationality data to your books to track this!
          </p>
        )}
      </div>
    </div>
  );
}
