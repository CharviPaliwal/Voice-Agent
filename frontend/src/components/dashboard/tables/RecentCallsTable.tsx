import { useRecentCalls } from "@/hooks/useRecentCalls";

export default function RecentCallsTable() {
  const { data, isLoading, error } = useRecentCalls();

  console.log("Recent Calls Query:", {
    data,
    isArray: Array.isArray(data),
    type: typeof data,
    error,
  });

  // Always ensure we have an array
  const calls = Array.isArray(data) ? data : [];

  if (isLoading) {
    return (
      <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-sm">
        <h2 className="mb-5 text-xl font-semibold">Recent Calls</h2>
        <p className="text-slate-500">Loading...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="rounded-3xl border border-red-200 bg-white p-6 shadow-sm">
        <h2 className="mb-5 text-xl font-semibold">Recent Calls</h2>
        <p className="text-red-500">
          Failed to load recent calls.
        </p>
      </div>
    );
  }

  return (
    <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-sm">
      <div className="mb-5">
        <h2 className="text-xl font-semibold">
          Recent Calls
        </h2>
      </div>

      <table className="w-full">
        <thead>
          <tr className="border-b text-left text-sm text-slate-500">
            <th className="pb-3">Lead</th>
            <th className="pb-3">Status</th>
            <th className="pb-3">Duration</th>
          </tr>
        </thead>

        <tbody>
          {calls.length === 0 ? (
            <tr>
              <td
                colSpan={3}
                className="py-6 text-center text-slate-500"
              >
                No recent calls found.
              </td>
            </tr>
          ) : (
            calls.map((call: any) => (
              <tr
                key={call.call_id}
                className="border-b last:border-none"
              >
                <td className="py-4 font-medium">
                  {call.name}
                </td>

                <td>{call.status}</td>

                <td>{call.duration ?? 0}s</td>
              </tr>
            ))
          )}
        </tbody>
      </table>
    </div>
  );
}