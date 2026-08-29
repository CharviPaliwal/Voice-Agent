import { useState } from "react";
import { X } from "lucide-react";
import axios from "axios";
import { useCreateLead } from "@/hooks/useCreateLead";

interface Props {
  open: boolean;
  onClose: () => void;
}

export default function AddLeadModal({
  open,
  onClose,
}: Props) {
  const { mutate, isPending } = useCreateLead();

  const [form, setForm] = useState({
    name: "",
    phone: "",
    email: "",
    city: "",
    budget: "",
    property_type: "",
    bedrooms: "",
    source: "Manual",
    notes: "",
    auto_call_mode: "default" as "default" | "immediate" | "scheduled" | "none",
    auto_call_delay_minutes: 5,
    auto_call_scheduled_at: "",
  });

  if (!open) return null;

  function updateField(
    key: keyof typeof form,
    value: string
  ) {
    setForm((prev) => ({
      ...prev,
      [key]: value,
    }));
  }

  function handleSave() {
    mutate(form, {
      onSuccess: () => {
        setForm({
          name: "",
          phone: "",
          email: "",
          city: "",
          budget: "",
          property_type: "",
          bedrooms: "",
          source: "Manual",
          notes: "",
          auto_call_mode: "default",
          auto_call_delay_minutes: 5,
          auto_call_scheduled_at: "",
        });

        onClose();
      },

      onError: (error: unknown) => {
  console.error("Create Lead Error:", error);

  if (axios.isAxiosError(error) && error.response) {
    console.log("Status:", error.response.status);
    console.log("Data:", error.response.data);

    alert(
      `Error ${error.response.status}\n${JSON.stringify(error.response.data, null, 2)}`
    );
  } else {
    alert(error instanceof Error ? error.message : "Unable to create lead.");
  }
},
    });
  }

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-950/30 p-4 backdrop-blur-sm" role="dialog" aria-modal="true" aria-labelledby="add-lead-title">
      <div className="w-full max-w-3xl overflow-hidden rounded-2xl bg-white shadow-2xl shadow-slate-950/15">

        <div className="flex items-start justify-between border-b border-slate-100 px-5 py-5 sm:px-7">
          <div><h2 id="add-lead-title" className="text-xl font-semibold tracking-tight text-slate-900">
            Add New Lead
          </h2><p className="mt-1 text-sm text-slate-500">Create a new prospect in the sales workspace.</p></div>

          <button onClick={onClose} className="focus-ring inline-flex size-9 items-center justify-center rounded-lg text-slate-400 hover:bg-slate-100 hover:text-slate-700" aria-label="Close dialog">
            <X size={22} />
          </button>
        </div>

        <div className="grid gap-4 px-5 py-5 sm:grid-cols-2 sm:px-7">

          <input
            value={form.name}
            onChange={(e) =>
              updateField("name", e.target.value)
            }
            placeholder="Full Name"
            className="focus-ring h-11 rounded-xl border border-slate-200 px-3 text-sm outline-none transition focus:border-indigo-300"
          />

          <select value={form.auto_call_mode} onChange={(e) => updateField("auto_call_mode", e.target.value)} className="focus-ring h-11 rounded-xl border border-slate-200 px-3 text-sm outline-none transition focus:border-indigo-300">
            <option value="default">Auto call: Use agent default</option>
            <option value="immediate">Auto call: Immediately</option>
            <option value="scheduled">Auto call: Schedule</option>
            <option value="none">Auto call: Do not call</option>
          </select>

          {form.auto_call_mode === "scheduled" && <input type="datetime-local" value={form.auto_call_scheduled_at} onChange={(e) => updateField("auto_call_scheduled_at", e.target.value)} className="focus-ring h-11 rounded-xl border border-slate-200 px-3 text-sm outline-none transition focus:border-indigo-300" />}

          <input
            value={form.phone}
            onChange={(e) =>
              updateField("phone", e.target.value)
            }
            placeholder="Phone Number"
            className="focus-ring h-11 rounded-xl border border-slate-200 px-3 text-sm outline-none transition focus:border-indigo-300"
          />

          <input
            value={form.email}
            onChange={(e) =>
              updateField("email", e.target.value)
            }
            placeholder="Email"
            className="focus-ring h-11 rounded-xl border border-slate-200 px-3 text-sm outline-none transition focus:border-indigo-300"
          />

          <input
            value={form.city}
            onChange={(e) =>
              updateField("city", e.target.value)
            }
            placeholder="City"
            className="focus-ring h-11 rounded-xl border border-slate-200 px-3 text-sm outline-none transition focus:border-indigo-300"
          />

          <input
            value={form.budget}
            onChange={(e) =>
              updateField("budget", e.target.value)
            }
            placeholder="Budget"
            className="focus-ring h-11 rounded-xl border border-slate-200 px-3 text-sm outline-none transition focus:border-indigo-300"
          />

          <input
            value={form.property_type}
            onChange={(e) =>
              updateField("property_type", e.target.value)
            }
            placeholder="Property Type"
            className="focus-ring h-11 rounded-xl border border-slate-200 px-3 text-sm outline-none transition focus:border-indigo-300"
          />

          <input
            value={form.bedrooms}
            onChange={(e) =>
              updateField("bedrooms", e.target.value)
            }
            placeholder="Bedrooms"
            className="focus-ring h-11 rounded-xl border border-slate-200 px-3 text-sm outline-none transition focus:border-indigo-300"
          />

          <input
            value={form.source}
            onChange={(e) =>
              updateField("source", e.target.value)
            }
            placeholder="Source"
            className="focus-ring h-11 rounded-xl border border-slate-200 px-3 text-sm outline-none transition focus:border-indigo-300"
          />

        </div>

        <textarea
          value={form.notes}
          onChange={(e) =>
            updateField("notes", e.target.value)
          }
          placeholder="Notes"
          className="focus-ring mx-5 mb-5 h-28 w-[calc(100%-2.5rem)] rounded-xl border border-slate-200 p-3 text-sm outline-none transition focus:border-indigo-300 sm:mx-7 sm:w-[calc(100%-3.5rem)]"
        />

        <div className="flex justify-end gap-3 border-t border-slate-100 px-5 py-4 sm:px-7">

          <button
            onClick={onClose}
            className="focus-ring h-10 rounded-xl border border-slate-200 px-4 text-sm font-semibold text-slate-700 transition hover:bg-slate-50"
          >
            Cancel
          </button>

          <button
            disabled={isPending}
            onClick={handleSave}
            className="focus-ring h-10 rounded-xl bg-indigo-600 px-4 text-sm font-semibold text-white transition hover:bg-indigo-700 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {isPending ? "Saving..." : "Save Lead"}
          </button>

        </div>

      </div>
    </div>
  );
}
