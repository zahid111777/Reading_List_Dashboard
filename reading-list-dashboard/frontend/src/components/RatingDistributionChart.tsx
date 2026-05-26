"use client";
import {
  BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer,
} from "recharts";

interface RatingDistributionChartProps {
  distribution: Record<number, number>;
}

export default function RatingDistributionChart({
  distribution,
}: RatingDistributionChartProps) {
  const chartData = [1, 2, 3, 4, 5].map((star) => ({
    rating: `${star}★`,
    count: distribution?.[star] || 0,
  }));

  return (
    <ResponsiveContainer width="100%" height={250}>
      <BarChart data={chartData}>
        <CartesianGrid strokeDasharray="3 3" stroke="#f0f0f0" />
        <XAxis dataKey="rating" tick={{ fontSize: 12 }} />
        <YAxis tick={{ fontSize: 12 }} allowDecimals={false} />
        <Tooltip />
        <Bar dataKey="count" fill="#F59E0B" radius={[4, 4, 0, 0]} name="Books" />
      </BarChart>
    </ResponsiveContainer>
  );
}
