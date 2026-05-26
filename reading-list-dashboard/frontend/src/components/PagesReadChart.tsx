"use client";
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
} from "recharts";

interface PagesReadChartProps {
  months: string[];
  pages: number[];
}

export default function PagesReadChart({ months, pages }: PagesReadChartProps) {
  if (!months?.length) {
    return <p className="text-sm text-gray-400">No data yet</p>;
  }

  const chartData = months.map((m, i) => ({
    month: m,
    pages: pages[i] || 0,
  }));

  return (
    <ResponsiveContainer width="100%" height={300}>
      <BarChart data={chartData}>
        <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
        <XAxis dataKey="month" tick={{ fontSize: 11 }} angle={-20} textAnchor="end" height={50} />
        <YAxis tick={{ fontSize: 12 }} />
        <Tooltip />
        <Bar dataKey="pages" fill="#8B4513" radius={[4, 4, 0, 0]} name="Pages" />
      </BarChart>
    </ResponsiveContainer>
  );
}
