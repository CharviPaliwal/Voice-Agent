import { useState } from "react";

import LeadsTable from "@/components/leads/LeadsTable";
import LeadToolbar from "@/components/leads/LeadToolbar";
import AddLeadModal from "@/components/leads/AddLeadModal";

export default function LeadsPage() {
  const [search, setSearch] = useState("");
  const [open, setOpen] = useState(false);

  return (
    <>
      <div>

        <h1 className="text-4xl font-bold">
          Leads
        </h1>

        <p className="mb-6 text-slate-500">
          Manage all customer leads.
        </p>

        <LeadToolbar
          search={search}
          setSearch={setSearch}
          onAdd={() => setOpen(true)}
        />

        <LeadsTable search={search} />

      </div>

      <AddLeadModal
        open={open}
        onClose={() => setOpen(false)}
      />
    </>
  );
}