import { useState } from "react";
import { X } from "lucide-react";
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
        });

        onClose();
      },

      onError: (error: any) => {
  console.error("Create Lead Error:", error);

  if (error.response) {
    console.log("Status:", error.response.status);
    console.log("Data:", error.response.data);

    alert(
      `Error ${error.response.status}\n${JSON.stringify(error.response.data, null, 2)}`
    );
  } else {
    alert(error.message);
  }
},
    });
  }

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/40">
      <div className="w-full max-w-3xl rounded-3xl bg-white p-8 shadow-xl">

        <div className="mb-6 flex items-center justify-between">
          <h2 className="text-2xl font-bold">
            Add New Lead
          </h2>

          <button onClick={onClose}>
            <X size={22} />
          </button>
        </div>

        <div className="grid grid-cols-2 gap-4">

          <input
            value={form.name}
            onChange={(e) =>
              updateField("name", e.target.value)
            }
            placeholder="Full Name"
            className="rounded-xl border border-slate-300 p-3"
          />

          <input
            value={form.phone}
            onChange={(e) =>
              updateField("phone", e.target.value)
            }
            placeholder="Phone Number"
            className="rounded-xl border border-slate-300 p-3"
          />

          <input
            value={form.email}
            onChange={(e) =>
              updateField("email", e.target.value)
            }
            placeholder="Email"
            className="rounded-xl border border-slate-300 p-3"
          />

          <input
            value={form.city}
            onChange={(e) =>
              updateField("city", e.target.value)
            }
            placeholder="City"
            className="rounded-xl border border-slate-300 p-3"
          />

          <input
            value={form.budget}
            onChange={(e) =>
              updateField("budget", e.target.value)
            }
            placeholder="Budget"
            className="rounded-xl border border-slate-300 p-3"
          />

          <input
            value={form.property_type}
            onChange={(e) =>
              updateField("property_type", e.target.value)
            }
            placeholder="Property Type"
            className="rounded-xl border border-slate-300 p-3"
          />

          <input
            value={form.bedrooms}
            onChange={(e) =>
              updateField("bedrooms", e.target.value)
            }
            placeholder="Bedrooms"
            className="rounded-xl border border-slate-300 p-3"
          />

          <input
            value={form.source}
            onChange={(e) =>
              updateField("source", e.target.value)
            }
            placeholder="Source"
            className="rounded-xl border border-slate-300 p-3"
          />

        </div>

        <textarea
          value={form.notes}
          onChange={(e) =>
            updateField("notes", e.target.value)
          }
          placeholder="Notes"
          className="mt-4 h-32 w-full rounded-xl border border-slate-300 p-3"
        />

        <div className="mt-6 flex justify-end gap-3">

          <button
            onClick={onClose}
            className="rounded-xl border border-slate-300 px-5 py-2"
          >
            Cancel
          </button>

          <button
            disabled={isPending}
            onClick={handleSave}
            className="rounded-xl bg-blue-600 px-5 py-2 text-white transition hover:bg-blue-700 disabled:cursor-not-allowed disabled:opacity-50"
          >
            {isPending ? "Saving..." : "Save Lead"}
          </button>

        </div>

      </div>
    </div>
  );
}