import { Eye, Pencil, Phone } from "lucide-react";
import { useNavigate } from "react-router-dom"
import { useLeads } from "@/hooks/useLeads";
import { useStartCall } from "@/hooks/useStartCall";;


interface Props {
  search: string;
}

export default function LeadsTable({ search }: Props) {
  const navigate = useNavigate();

  const { data, isLoading, error } = useLeads();
  const startCall = useStartCall();
  const leads = Array.isArray(data) ? data : [];

  const searchText = (search ?? "").toLowerCase();

  const filtered = leads.filter((lead: any) => {
    const name = (lead.name ?? "").toLowerCase();
    const phone = String(lead.phone ?? "");

    return (
      name.includes(searchText) ||
      phone.includes(searchText)
    );
  });

  if (isLoading) {
    return <div>Loading leads...</div>;
  }

  if (error) {
    return <div>Failed to load leads.</div>;
  }

  return (
    <div className="overflow-hidden rounded-2xl border bg-white shadow-sm">
      <table className="w-full">
        <thead className="bg-slate-100">
          <tr>
            <th className="p-4 text-left">Name</th>
            <th className="p-4 text-left">Phone</th>
            <th className="p-4 text-left">City</th>
            <th className="p-4 text-left">Budget</th>
            <th className="p-4 text-left">Status</th>
            <th className="p-4 text-center">Actions</th>
          </tr>
        </thead>

        <tbody>
          {filtered.map((lead: any) => (
            <tr key={lead.id} className="border-t">
              <td className="p-4">{lead.name}</td>
              <td className="p-4">{lead.phone}</td>
              <td className="p-4">{lead.city}</td>
              <td className="p-4">{lead.budget}</td>
              <td className="p-4">{lead.status}</td>

              <td className="p-4">
                <div className="flex justify-center gap-3">

                  <button
                    onClick={() => navigate(`/leads/${lead.id}`)}
                    className="rounded p-1 transition hover:bg-slate-100"
                    title="View Lead"
                  >
                    <Eye size={18} />
                  </button>

                  <button
                    className="rounded p-1 transition hover:bg-slate-100"
                    title="Edit Lead"
                  >
                    <Pencil size={18} />
                  </button>

                  <button
  onClick={async () => {
    try {
      await startCall.mutateAsync(lead.id);
      alert(`📞 Calling ${lead.name}...`);
    } catch (err) {
      console.error(err);
      alert("Failed to start call.");
    }
  }}
  disabled={startCall.isPending}
  className="rounded p-1 transition hover:bg-slate-100 disabled:opacity-50"
  title="Call Lead"
>
  <Phone size={18} />
</button>

                </div>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}