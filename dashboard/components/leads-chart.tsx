"use client";

import { Bar, BarChart, ResponsiveContainer, XAxis, YAxis, Tooltip } from "recharts";

const data = [
  { name: "الشيخ زايد", total: 45 },
  { name: "6 أكتوبر", total: 30 },
  { name: "الساحل الشمالي", total: 85 },
  { name: "التجمع الخامس", total: 60 },
  { name: "العاصمة الإدارية", total: 40 },
];

export function LeadsChart() {
  return (
    <ResponsiveContainer width="100%" height="100%">
      <BarChart data={data} margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
        <XAxis
          dataKey="name"
          stroke="#94a3b8"
          fontSize={12}
          tickLine={false}
          axisLine={false}
        />
        <YAxis
          stroke="#94a3b8"
          fontSize={12}
          tickLine={false}
          axisLine={false}
          tickFormatter={(value) => `${value}`}
        />
        <Tooltip cursor={{ fill: '#1e293b' }} contentStyle={{ backgroundColor: '#0f172a', borderColor: '#1e293b', borderRadius: '8px', color: '#fff' }} />
        <Bar dataKey="total" fill="#3b82f6" radius={[4, 4, 0, 0]} className="hover:fill-blue-400 transition-all duration-300" />
      </BarChart>
    </ResponsiveContainer>
  );
}
