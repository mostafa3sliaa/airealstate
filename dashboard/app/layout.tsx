import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
  title: "العملاء العقاريين | الذكاء الاصطناعي",
  description: "لوحة تحكم نظام استخراج العملاء العقاريين بالذكاء الاصطناعي",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="ar" dir="rtl" className="dark">
      <body className={`${inter.className} bg-slate-950 text-slate-50 min-h-screen`}>
        <div className="flex h-screen overflow-hidden">
          {/* Sidebar */}
          <aside className="w-64 bg-slate-900 border-l border-slate-800 flex flex-col">
            <div className="p-6 border-b border-slate-800">
              <h1 className="text-xl font-bold text-blue-500 flex items-center gap-2">
                <span className="text-2xl">⚡</span>
                RealEstate AI
              </h1>
            </div>
            <nav className="flex-1 px-4 py-6 space-y-3">
              <a href="/" className="block px-4 py-3 rounded-lg bg-blue-600/10 text-blue-500 font-medium border border-blue-500/20 hover:bg-blue-600/20 transition">
                الرئيسية
              </a>
              <a href="/leads" className="block px-4 py-3 rounded-lg text-slate-300 hover:bg-slate-800 hover:text-white transition">
                العملاء المحتملين
              </a>
              <a href="#" className="block px-4 py-3 rounded-lg text-slate-300 hover:bg-slate-800 hover:text-white transition opacity-50 cursor-not-allowed">
                الإعدادات
              </a>
            </nav>
          </aside>
          
          {/* Main Content */}
          <main className="flex-1 overflow-y-auto bg-slate-950">
            <div className="p-8 max-w-7xl mx-auto">
              {children}
            </div>
          </main>
        </div>
      </body>
    </html>
  );
}
