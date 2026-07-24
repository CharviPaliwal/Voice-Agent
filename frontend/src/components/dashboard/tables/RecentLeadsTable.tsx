import { useRecentLeads } from "@/hooks/useRecentLeads";

export default function RecentLeadsTable() {
  const { data, isLoading } = useRecentLeads();

console.log("Recent Leads:", data);

  return (
    <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-sm">
      <div className="mb-5 flex items-center justify-between">
        <h2 className="text-xl font-semibold">
          Recent Leads
        </h2>
      </div>

      {isLoading ? (
        <p className="text-slate-500">Loading...</p>
      ) : (
        <table className="w-full">
          <thead>
            <tr className="border-b text-left text-sm text-slate-500">
              <th className="pb-3">Name</th>
              <th className="pb-3">City</th>
              <th className="pb-3">Budget</th>
              <th className="pb-3">Status</th>
            </tr>
          </thead>

          <tbody>
            {Array.isArray(data) &&
              data.map((lead: any) => (
              <tr
                key={lead.id}
                className="border-b last:border-none"
              >
                <td className="py-4 font-medium">
                  {lead.name}
                </td>

                <td>{lead.city}</td>

                <td>₹{lead.budget}</td>

                <td>
                  <span className="rounded-full bg-blue-50 px-3 py-1 text-sm text-blue-600">
                    {lead.status}
                  </span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}