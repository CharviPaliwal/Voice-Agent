import AIStatusCard from "../cards/AIStatusCard";
import LeadPipelineChart from "../charts/LeadPipelineChart";

export default function DashboardOverview() {
  return (
    <div className="mt-6 grid gap-5 xl:grid-cols-[minmax(0,1.7fr)_minmax(280px,0.8fr)]">
      <LeadPipelineChart />
      <AIStatusCard />
    </div>
  );
}
