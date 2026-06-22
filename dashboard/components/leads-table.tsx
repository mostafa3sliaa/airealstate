"use client";

import { useEffect, useState } from "react";
import axios from "axios";
import { Download, Search } from "lucide-react";

export function LeadsTable() {
  const [leads, setLeads] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchLeads = async () => {
      try {
        // في بيئة التطوير سيحاول جلب البيانات، وإذا لم تكن متوفرة سيعرض فارغاً.
        const res = await axios.get("http://localhost:8000/api/leads");
        setLeads(res.data);
      } catch (error) {
        console.error("Error fetching leads:", error);
      } finally {
        setLoading(false);
      }
    };
    fetchLeads();
  }, []);

  const handleExport = () => {
    window.open("http://localhost:8000/api/export/excel", "_blank");
  };

  return (
    <div className="bg-slate-900 border border-slate-800 rounded-xl overflow-hidden shadow-xl shadow-black/50">
      <div className="p-5 border-b border-slate-800 flex justify-between items-center bg-slate-900/80 backdrop-blur-md">
        <div className="relative w-72">
          <Search className="absolute right-3 top-2.5 h-4 w-4 text-slate-400" />
          <input
            placeholder="بحث عن عميل أو موقع..."
            className="w-full bg-slate-950 border border-slate-700 rounded-lg py-2 pr-10 pl-4 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 focus:border-transparent transition-all placeholder:text-slate-500"
          />
        </div>
        <button
          onClick={handleExport}
          className="flex items-center gap-2 bg-gradient-to-r from-emerald-500 to-emerald-600 hover:from-emerald-600 hover:to-emerald-700 text-white px-5 py-2.5 rounded-lg text-sm font-medium transition-all shadow-lg shadow-emerald-900/20 hover:shadow-emerald-900/40"
        >
          <Download className="w-4 h-4" />
          تصدير Excel
        </button>
      </div>
      
      <div className="overflow-x-auto">
        <table className="w-full text-right text-sm">
          <thead className="bg-slate-950/50 text-slate-400 border-b border-slate-800">
            <tr>
              <th className="px-6 py-4 font-medium">الاسم</th>
              <th className="px-6 py-4 font-medium">النية</th>
              <th className="px-6 py-4 font-medium">العقار</th>
              <th className="px-6 py-4 font-medium">المكان</th>
              <th className="px-6 py-4 font-medium">الميزانية</th>
              <th className="px-6 py-4 font-medium">التقييم</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-slate-800/50">
            {loading ? (
              <tr><td colSpan={6} className="text-center py-12 text-slate-400 animate-pulse">جاري التحميل...</td></tr>
            ) : leads.length === 0 ? (
              <tr><td colSpan={6} className="text-center py-12 text-slate-500">لا يوجد عملاء متاحين حالياً.</td></tr>
            ) : (
              leads.map((lead, idx) => (
                <tr key={idx} className="hover:bg-slate-800/50 transition-colors group">
                  <td className="px-6 py-4 font-medium text-slate-200 group-hover:text-white transition-colors">{lead.lead_name}</td>
                  <td className="px-6 py-4">
                    <span className={`px-2.5 py-1 rounded-md text-xs font-medium border ${lead.intent === 'buyer' ? 'bg-emerald-500/10 text-emerald-400 border-emerald-500/20' : lead.intent === 'seller' ? 'bg-purple-500/10 text-purple-400 border-purple-500/20' : 'bg-slate-500/10 text-slate-400 border-slate-500/20'}`}>
                      {lead.intent === 'buyer' ? 'مشتري' : lead.intent === 'seller' ? 'بائع' : lead.intent}
                    </span>
                  </td>
                  <td className="px-6 py-4 text-slate-300">{lead.property_type || 'غير محدد'}</td>
                  <td className="px-6 py-4 text-slate-300">{lead.location || 'غير محدد'}</td>
                  <td className="px-6 py-4 text-slate-300">{lead.budget_max ? `${lead.budget_max.toLocaleString()} جنيه` : 'غير محدد'}</td>
                  <td className="px-6 py-4">
                    <div className="flex items-center gap-2">
                      <div className="w-full bg-slate-800 rounded-full h-1.5 max-w-[60px]">
                        <div className={`h-1.5 rounded-full ${lead.score >= 80 ? 'bg-orange-500' : lead.score >= 50 ? 'bg-blue-500' : 'bg-slate-500'}`} style={{ width: `${lead.score}%` }}></div>
                      </div>
                      <span className={`text-xs font-bold ${lead.score >= 80 ? 'text-orange-400' : lead.score >= 50 ? 'text-blue-400' : 'text-slate-400'}`}>
                        {lead.score}
                      </span>
                    </div>
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </div>
  );
}
