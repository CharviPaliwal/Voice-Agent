import RecentCallsTable from "../tables/RecentCallsTable";
import RecentLeadsTable from "../tables/RecentLeadsTable";

export default function DashboardContent() {
  return (
    <div className="mt-8 grid grid-cols-2 gap-6">
      <RecentLeadsTable />
      <RecentCallsTable />
    </div>
  );
}