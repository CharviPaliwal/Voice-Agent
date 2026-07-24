import AIStatusCard from "../cards/AIStatusCard";

export default function DashboardOverview() {
  return (
    <div className="mt-8 grid grid-cols-3 gap-6">
      <div className="col-span-2 rounded-3xl border border-slate-200 bg-white p-6 shadow-sm">
        <h2 className="mb-6 text-xl font-semibold">
          Lead Pipeline
        </h2>

        <div className="flex h-80 items-center justify-center rounded-2xl bg-slate-100 text-slate-500">
          Pipeline Chart Coming Soon
        </div>
      </div>

      <AIStatusCard />
    </div>
  );
}