import { LeadsTable } from "@/components/leads-table";

export default function LeadsPage() {
  return (
    <div className="space-y-8 animate-in fade-in duration-500">
      <div>
        <h2 className="text-3xl font-bold tracking-tight">العملاء المحتملين (Leads)</h2>
        <p className="text-slate-400 mt-2 text-lg">جدول بجميع العملاء الذين تم استخراجهم وتحليلهم بدقة عبر الذكاء الاصطناعي.</p>
      </div>
      
      <LeadsTable />
    </div>
  );
}
