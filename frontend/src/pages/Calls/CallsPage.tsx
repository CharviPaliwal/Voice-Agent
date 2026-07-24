import { Phone, Clock, User, MapPin } from "lucide-react";
import { useCallHistory } from "@/hooks/useCallHistory";

export default function CallsPage() {
  const { data, isLoading, error } = useCallHistory();

  if (isLoading) {
    return (
      <div className="p-8">
        <h1 className="text-3xl font-bold">Call History</h1>
        <p className="mt-6">Loading...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="p-8">
        <h1 className="text-3xl font-bold">Call History</h1>
        <p className="mt-6 text-red-500">
          Failed to load call history.
        </p>
      </div>
    );
  }

  return (
    <div className="space-y-6 p-8">

      <div>
        <h1 className="text-3xl font-bold">
          Call History
        </h1>

        <p className="mt-2 text-slate-500">
          Review every AI conversation with your leads.
        </p>
      </div>

      {data?.length === 0 && (
        <div className="rounded-2xl border bg-white p-10 text-center">
          No call history available.
        </div>
      )}

      <div className="space-y-5">

        {data?.map((call: any) => (

          <div
            key={call.call_id}
            className="rounded-2xl border bg-white p-6 shadow-sm"
          >

            <div className="flex items-start justify-between">

              <div>

                <div className="flex items-center gap-2">

                  <User size={18} />

                  <h2 className="text-xl font-semibold">
                    {call.lead_name}
                  </h2>

                </div>

                <p className="mt-2 flex items-center gap-2 text-slate-500">
                  <Phone size={16} />
                  {call.phone}
                </p>

                <p className="mt-2 flex items-center gap-2 text-slate-500">
                  <MapPin size={16} />
                  {call.city}
                </p>

              </div>

              <span
                className={`rounded-full px-4 py-2 text-sm font-medium
                  ${
                    call.status === "completed"
                      ? "bg-green-100 text-green-700"
                      : call.status === "failed"
                      ? "bg-red-100 text-red-700"
                      : "bg-yellow-100 text-yellow-700"
                  }`}
              >
                {call.status}
              </span>

            </div>

            <div className="mt-6 flex items-center gap-8 text-slate-600">

              <div className="flex items-center gap-2">

                <Clock size={16} />

                <span>
                  {call.duration ?? 0} sec
                </span>

              </div>

              <span>
                {new Date(call.started_at).toLocaleString()}
              </span>

            </div>

            <div className="mt-6 rounded-xl bg-slate-50 p-5">

              <h3 className="font-semibold">
                AI Summary
              </h3>

              <p className="mt-2 text-slate-600">
                {call.summary || "No summary available."}
              </p>

            </div>

          </div>

        ))}

      </div>

    </div>
  );
}