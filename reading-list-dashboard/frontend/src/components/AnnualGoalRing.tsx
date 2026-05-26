"use client";

interface AnnualGoalRingProps {
  completed: number;
  target: number;
  projected?: number;
}

export default function AnnualGoalRing({
  completed,
  target,
  projected,
}: AnnualGoalRingProps) {
  const percentage = Math.min((completed / target) * 100, 100);
  const radius = 80;
  const circumference = 2 * Math.PI * radius;
  const offset = circumference - (percentage / 100) * circumference;

  return (
    <div className="flex flex-col items-center">
      <div className="relative w-48 h-48">
        <svg className="w-full h-full -rotate-90" viewBox="0 0 200 200">
          <circle
            cx="100"
            cy="100"
            r={radius}
            strokeWidth="12"
            fill="none"
            className="stroke-gray-200"
          />
          <circle
            cx="100"
            cy="100"
            r={radius}
            strokeWidth="12"
            fill="none"
            strokeLinecap="round"
            className="stroke-[#8B4513] transition-all duration-1000"
            style={{
              strokeDasharray: circumference,
              strokeDashoffset: offset,
            }}
          />
        </svg>
        <div className="absolute inset-0 flex flex-col items-center justify-center">
          <span className="text-3xl font-bold text-[#1E293B]">{completed}</span>
          <span className="text-sm text-gray-500">of {target} books</span>
        </div>
      </div>
      {projected !== undefined && (
        <p className="text-sm text-gray-500 mt-2">
          Projected: <span className="font-medium text-[#1E293B]">{projected}</span> by year end
        </p>
      )}
    </div>
  );
}
