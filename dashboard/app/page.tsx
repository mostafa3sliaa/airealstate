import { KpiCards } from "@/components/kpi-cards";
import { LeadsChart } from "@/components/leads-chart";

export default function Home() {
  return (
    <div className="space-y-8 animate-in fade-in duration-500">
      <div>
        <h2 className="text-3xl font-bold tracking-tight">نظرة عامة</h2>
        <p className="text-slate-400 mt-2">إحصائيات النظام والعملاء المستخرجين مؤخراً.</p>
      </div>
      
      <KpiCards />
      
      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-7">
        <div className="col-span-4 bg-slate-900 p-6 rounded-xl border border-slate-800">
          <h3 className="text-xl font-semibold mb-6">العملاء حسب الموقع</h3>
          <div className="h-[300px] w-full">
             <LeadsChart />
          </div>
        </div>
        <div className="col-span-3 bg-slate-900 p-6 rounded-xl border border-slate-800">
          <h3 className="text-xl font-semibold mb-6">أحدث العملاء النشطين</h3>
          <div className="space-y-6">
             {/* Mock recent leads */}
             <div className="flex justify-between items-center pb-4 border-b border-slate-800">
               <div>
                 <p className="font-medium text-lg">مشتري - فيلا</p>
                 <p className="text-sm text-slate-400 mt-1">الشيخ زايد - ميزانية: 12 مليون</p>
               </div>
               <span className="px-3 py-1 bg-green-500/20 text-green-400 rounded-md text-sm font-bold">سكور: 92</span>
             </div>
             <div className="flex justify-between items-center pb-4 border-b border-slate-800">
               <div>
                 <p className="font-medium text-lg">بائع - شقة</p>
                 <p className="text-sm text-slate-400 mt-1">التجمع الخامس - استلام فوري</p>
               </div>
               <span className="px-3 py-1 bg-blue-500/20 text-blue-400 rounded-md text-sm font-bold">سكور: 75</span>
             </div>
             <div className="flex justify-between items-center">
               <div>
                 <p className="font-medium text-lg">مشتري - شاليه</p>
                 <p className="text-sm text-slate-400 mt-1">الساحل الشمالي</p>
               </div>
               <span className="px-3 py-1 bg-orange-500/20 text-orange-400 rounded-md text-sm font-bold">سكور: 88</span>
             </div>
          </div>
        </div>
      </div>
    </div>
  );
}
