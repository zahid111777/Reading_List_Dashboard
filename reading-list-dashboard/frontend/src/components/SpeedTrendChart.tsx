"use client";
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
} from "recharts";

interface SpeedTrendChartProps {
  data: { title: string; pages_per_day: number; finish_date: string }[];
}

export default function SpeedTrendChart({ data }: SpeedTrendChartProps) {
  if (!data?.length) {
    return <p className="text-sm text-gray-400">Not enough data yet</p>;
  }

  const chartData = data.map((d) => ({
    name: d.title.length > 15 ? d.title.slice(0, 15) + "..." : d.title,
    speed: d.pages_per_day,
  }));

  return (
    <ResponsiveContainer width="100%" height={300}>
      <LineChart data={chartData}>
        <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
        <XAxis dataKey="name" tick={{ fontSize: 11 }} angle={-20} textAnchor="end" height={60} />
        <YAxis tick={{ fontSize: 12 }} />
        <Tooltip />
        <Line
          type="monotone"
          dataKey="speed"
          stroke="#8B4513"
          strokeWidth={2}
          dot={{ fill: "#8B4513", r: 4 }}
          name="Pages/day"
        />
      </LineChart>
    </ResponsiveContainer>
  );
}
