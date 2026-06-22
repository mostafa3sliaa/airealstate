"use client";

import { useEffect, useState } from "react";
import { Users, Flame, Home, Building } from "lucide-react";
import axios from "axios";

export function KpiCards() {
  const [stats, setStats] = useState({
    total_leads: 0,
    hot_leads: 0,
    buyers: 0,
    sellers: 0,
  });

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const res = await axios.get("http://localhost:8000/api/stats");
        setStats(res.data);
      } catch (error) {
        console.error("Error fetching stats:", error);
      }
    };
    fetchStats();
  }, []);

  const cards = [
    { title: "إجمالي العملاء", value: stats.total_leads, icon: Users, color: "text-blue-500", bg: "bg-blue-500/10" },
    { title: "عملاء ساخنة (Hot)", value: stats.hot_leads, icon: Flame, color: "text-orange-500", bg: "bg-orange-500/10" },
    { title: "طلبات الشراء", value: stats.buyers, icon: Home, color: "text-green-500", bg: "bg-green-500/10" },
    { title: "عروض البيع", value: stats.sellers, icon: Building, color: "text-purple-500", bg: "bg-purple-500/10" },
  ];

  return (
    <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-4">
      {cards.map((card, i) => {
        const Icon = card.icon;
        return (
          <div key={i} className="bg-slate-900 border border-slate-800 p-6 rounded-xl flex items-center gap-4 transition-transform hover:-translate-y-1 hover:shadow-lg hover:shadow-blue-900/20 duration-300">
            <div className={`p-4 rounded-xl ${card.bg}`}>
              <Icon className={`w-8 h-8 ${card.color}`} />
            </div>
            <div>
              <p className="text-sm font-medium text-slate-400">{card.title}</p>
              <h4 className="text-3xl font-bold mt-1 text-slate-100">{card.value}</h4>
            </div>
          </div>
        );
      })}
    </div>
  );
}
