import PageContainer from "@/components/layout/PageContainer";
import SectionHeader from "@/components/common/SectionHeader";
import StatsGrid from "@/components/dashboard/sections/StatsGrid";
import DashboardContent from "@/components/dashboard/sections/DashboardContent";
import DashboardOverview from "@/components/dashboard/sections/DashboardOverview";
import { Link } from "react-router-dom";
import { Plus, PhoneCall } from "lucide-react";
export default function DashboardPage() {
  return (
    <PageContainer>
      <SectionHeader
        title="Command center"
        subtitle="A live view of your AI sales pipeline and conversation activity."
        action={<div className="flex gap-2"><Link to="/leads" className="focus-ring inline-flex h-10 items-center gap-2 rounded-xl border border-slate-200 bg-white px-3.5 text-sm font-semibold text-slate-700 transition hover:border-slate-300 hover:bg-slate-50"><PhoneCall size={16} />View calls</Link><Link to="/leads" className="focus-ring inline-flex h-10 items-center gap-2 rounded-xl bg-indigo-600 px-3.5 text-sm font-semibold text-white shadow-sm shadow-indigo-600/20 transition hover:bg-indigo-700"><Plus size={16} />New lead</Link></div>}
      />

      <StatsGrid />
      <DashboardOverview />
      <DashboardContent />
    </PageContainer>
  );
}
