import { useState } from "react";
import { Outlet } from "react-router-dom";
import { Menu} from "lucide-react";

import Sidebar from "@/components/layout/Sidebar";
import Navbar from "@/components/layout/Navbar";

export default function DashboardLayout() {
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [sidebarCompact, setSidebarCompact] = useState(false);

  return (
    <div className="flex h-screen overflow-hidden bg-[radial-gradient(circle_at_top_left,_#e5edff_0,_#f7f9fc_38%,_#f5f7fb_100%)]">

      {/* Mobile Overlay */}
      {sidebarOpen && (
        <div
          className="fixed inset-0 z-40 bg-black/40 lg:hidden"
          onClick={() => setSidebarOpen(false)}
        />
      )}

      {/* Desktop Sidebar */}
      <div className="hidden lg:flex">
        <Sidebar compact={sidebarCompact} onToggle={() => setSidebarCompact((value) => !value)} />
      </div>

      {/* Mobile Sidebar */}
      <div
        className={`fixed left-0 top-0 z-50 h-full transform transition-transform duration-300 lg:hidden ${
          sidebarOpen ? "translate-x-0" : "-translate-x-full"
        }`}
      >
        <Sidebar />
      </div>

      <div className="flex flex-1 flex-col overflow-hidden">

        {/* Mobile Header */}
        <div className="app-surface m-3 flex items-center justify-between rounded-xl px-3 py-2 lg:hidden">
          <button
            onClick={() => setSidebarOpen(true)}
            className="focus-ring rounded-lg p-2 hover:bg-slate-100"
            aria-label="Open navigation"
          >
            <Menu size={22} />
          </button>

          <h1 className="font-semibold tracking-tight">Batey AI</h1>

          <div className="w-8" />
        </div>

        <div className="hidden lg:block">
          <Navbar />
        </div>

        <main className="flex-1 overflow-y-auto">
          <Outlet />
        </main>

      </div>
    </div>
  );
}
