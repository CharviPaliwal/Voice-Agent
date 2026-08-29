import RecentCallsTable from "../tables/RecentCallsTable";
import RecentLeadsTable from "../tables/RecentLeadsTable";
import RecentAIReports from "../cards/RecentAIReports";
import CallReportDrawer from "@/components/calls/CallReportDrawer";
import { useState } from "react";

export default function DashboardContent() {
  const [reportCall, setReportCall] = useState<string | null>(null);
  return (
    <>
      <div className="mt-6 grid gap-5 xl:grid-cols-2">
        <RecentLeadsTable />
        <RecentCallsTable />
      </div>
      <div className="mt-5"><RecentAIReports onOpen={setReportCall} /></div>
      <CallReportDrawer callSessionId={reportCall} onClose={() => setReportCall(null)} />
    </>
  );
}
