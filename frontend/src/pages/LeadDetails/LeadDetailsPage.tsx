import { useState } from "react";
import { ArrowLeft, Pencil, Phone } from "lucide-react";
import { useNavigate, useParams } from "react-router-dom";

import { useLead } from "@/hooks/useLead";
import { useUpdateLead } from "@/hooks/useUpdateLead";
import { useStartCall } from "@/hooks/useStartCall";

export default function LeadDetailsPage() {
  const navigate = useNavigate();
  const { id } = useParams();

  const { data, isLoading, error } = useLead(id ?? "");
  const updateLead = useUpdateLead(id ?? "");
  const startCall = useStartCall();

  const [editing, setEditing] = useState(false);
  const [callStatus, setCallStatus] = useState("");

  if (isLoading) {
    return (
      <div className="p-8">
        <h2 className="text-xl font-semibold">Loading lead...</h2>
      </div>
    );
  }

  if (error) {
    return (
      <div className="p-8">
        <h2 className="text-xl font-semibold text-red-500">
          Failed to load lead.
        </h2>
      </div>
    );
  }

  if (!data) {
    return (
      <div className="p-8">
        <h2 className="text-xl font-semibold">
          Lead not found.
        </h2>
      </div>
    );
  }

  return (
    <>
      <div className="space-y-6">

        {/* Header */}

        <div className="rounded-3xl border border-slate-200 bg-white p-8 shadow-sm">

          <button
            onClick={() => navigate(-1)}
            className="mb-6 flex items-center gap-2 text-slate-500 hover:text-black"
          >
            <ArrowLeft size={18} />
            Back
          </button>

          <div className="flex items-center justify-between">

            <div>
              <h1 className="text-4xl font-bold">
                {data.name}
              </h1>

              <p className="mt-2 text-slate-500">
                Lead Profile
              </p>
            </div>

            <div className="flex gap-3">

              <button
                onClick={async () => {
                  if (!id) return;

                  try {
                    setCallStatus("📞 Calling...");

                    const response = await startCall.mutateAsync(id);

                    console.log(response);

                    setCallStatus("✅ Call Started Successfully");
                  } catch (err) {
                    console.error(err);
                    setCallStatus("❌ Failed to start call");
                  }
                }}
                disabled={startCall.isPending}
                className="flex items-center gap-2 rounded-xl bg-blue-600 px-5 py-3 text-white transition hover:bg-blue-700 disabled:cursor-not-allowed disabled:opacity-50"
              >
                <Phone size={18} />

                {startCall.isPending ? "Calling..." : "Call"}
              </button>

              <button
                onClick={() => setEditing(true)}
                className="flex items-center gap-2 rounded-xl border px-5 py-3 hover:bg-slate-100"
              >
                <Pencil size={18} />
                Edit
              </button>

            </div>

          </div>

          {callStatus && (
            <div className="mt-6 rounded-xl border border-blue-200 bg-blue-50 p-4">
              <p className="font-medium">
                {callStatus}
              </p>
            </div>
          )}

        </div>

        {/* Summary */}

        <div className="grid grid-cols-3 gap-6">

          <div className="rounded-2xl border bg-white p-6 shadow-sm">
            <p className="text-sm text-slate-500">
              Status
            </p>

            <p className="mt-2 text-2xl font-bold">
              {data.status}
            </p>
          </div>

          <div className="rounded-2xl border bg-white p-6 shadow-sm">
            <p className="text-sm text-slate-500">
              Budget
            </p>

            <p className="mt-2 text-2xl font-bold">
              {data.budget}
            </p>
          </div>

          <div className="rounded-2xl border bg-white p-6 shadow-sm">
            <p className="text-sm text-slate-500">
              Source
            </p>

            <p className="mt-2 text-2xl font-bold">
              {data.source}
            </p>
          </div>

        </div>

        {/* Lead Information */}

        <div className="rounded-3xl border bg-white p-8 shadow-sm">

          <h2 className="mb-6 text-2xl font-semibold">
            Lead Information
          </h2>

          <div className="grid grid-cols-2 gap-6">

            <div>
              <p className="text-slate-500">Phone</p>
              <p className="font-semibold">{data.phone}</p>
            </div>

            <div>
              <p className="text-slate-500">Email</p>
              <p className="font-semibold">{data.email}</p>
            </div>

            <div>
              <p className="text-slate-500">City</p>
              <p className="font-semibold">{data.city}</p>
            </div>

            <div>
              <p className="text-slate-500">Budget</p>
              <p className="font-semibold">{data.budget}</p>
            </div>

            <div>
              <p className="text-slate-500">Property Type</p>
              <p className="font-semibold">{data.property_type}</p>
            </div>

            <div>
              <p className="text-slate-500">Bedrooms</p>
              <p className="font-semibold">{data.bedrooms}</p>
            </div>

          </div>

        </div>

        {/* Notes */}

        <div className="rounded-3xl border bg-white p-8 shadow-sm">

          <h2 className="mb-4 text-2xl font-semibold">
            Notes
          </h2>

          <div className="rounded-xl bg-slate-100 p-5">
            {data.notes || "No notes available."}
          </div>

        </div>

        {/* AI Summary */}

        <div className="rounded-3xl border bg-white p-8 shadow-sm">

          <h2 className="mb-4 text-2xl font-semibold">
            AI Lead Summary
          </h2>

          <div className="rounded-xl bg-blue-50 p-5">
            AI-generated insights will appear here.
          </div>

        </div>

        {/* Call History */}

        <div className="rounded-3xl border bg-white p-8 shadow-sm">

          <h2 className="mb-4 text-2xl font-semibold">
            Call History
          </h2>

          <div className="rounded-xl bg-slate-100 p-5">
            No calls available yet.
          </div>

        </div>

      </div>

            {/* Edit Modal */}

      {editing && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/50">

          <div className="w-full max-w-2xl rounded-2xl bg-white p-8 shadow-xl">

            <h2 className="mb-6 text-2xl font-bold">
              Edit Lead
            </h2>

            <div className="grid grid-cols-2 gap-4">

              <input
                id="name"
                defaultValue={data.name}
                className="rounded-lg border border-slate-300 p-3 outline-none focus:border-blue-500"
                placeholder="Name"
              />

              <input
                id="phone"
                defaultValue={data.phone}
                className="rounded-lg border border-slate-300 p-3 outline-none focus:border-blue-500"
                placeholder="Phone"
              />

              <input
                id="email"
                defaultValue={data.email}
                className="rounded-lg border border-slate-300 p-3 outline-none focus:border-blue-500"
                placeholder="Email"
              />

              <input
                id="city"
                defaultValue={data.city}
                className="rounded-lg border border-slate-300 p-3 outline-none focus:border-blue-500"
                placeholder="City"
              />

              <input
                id="budget"
                defaultValue={data.budget}
                className="rounded-lg border border-slate-300 p-3 outline-none focus:border-blue-500"
                placeholder="Budget"
              />

              <input
                id="property_type"
                defaultValue={data.property_type}
                className="rounded-lg border border-slate-300 p-3 outline-none focus:border-blue-500"
                placeholder="Property Type"
              />

            </div>

            <textarea
              id="notes"
              defaultValue={data.notes}
              rows={5}
              className="mt-4 w-full rounded-lg border border-slate-300 p-3 outline-none focus:border-blue-500"
              placeholder="Notes"
            />

            <div className="mt-8 flex justify-end gap-3">
<button
  onClick={() => {
    alert("Button Clicked!");
    console.log("Button Clicked");
  }}
  className="flex items-center gap-2 rounded-xl bg-blue-600 px-5 py-3 text-white hover:bg-blue-700"
>
  <Phone size={18} />
  Call
</button>

              <button
                onClick={async () => {
                  try {
                    await updateLead.mutateAsync({
                      name: (
                        document.getElementById("name") as HTMLInputElement
                      ).value,

                      phone: (
                        document.getElementById("phone") as HTMLInputElement
                      ).value,

                      email: (
                        document.getElementById("email") as HTMLInputElement
                      ).value,

                      city: (
                        document.getElementById("city") as HTMLInputElement
                      ).value,

                      budget: (
                        document.getElementById("budget") as HTMLInputElement
                      ).value,

                      property_type: (
                        document.getElementById(
                          "property_type"
                        ) as HTMLInputElement
                      ).value,

                      notes: (
                        document.getElementById(
                          "notes"
                        ) as HTMLTextAreaElement
                      ).value,
                    });

                    setEditing(false);

                    alert("✅ Lead updated successfully!");
                  } catch (err) {
                    console.error(err);
                    alert("❌ Failed to update lead.");
                  }
                }}
                disabled={updateLead.isPending}
                className="rounded-lg bg-blue-600 px-6 py-2 text-white hover:bg-blue-700 disabled:cursor-not-allowed disabled:opacity-50"
              >
                {updateLead.isPending
                  ? "Saving..."
                  : "Save Changes"}
              </button>

            </div>

          </div>

        </div>
      )}
    </>
  );
}