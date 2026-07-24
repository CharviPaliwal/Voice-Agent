import { Search, Plus } from "lucide-react";

interface Props {
  search: string;
  setSearch: (value: string) => void;
  onAdd: () => void;
}

export default function LeadToolbar({
  search,
  setSearch,
  onAdd,
}: Props) {
  return (
    <div className="mb-6 flex items-center justify-between">

      <div className="relative w-80">
        <Search
          className="absolute left-3 top-3 text-slate-400"
          size={18}
        />

        <input
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          placeholder="Search leads..."
          className="w-full rounded-xl border py-2 pl-10 pr-4"
        />
      </div>

      <button
        onClick={onAdd}
        className="flex items-center gap-2 rounded-xl bg-blue-600 px-5 py-2 text-white"
      >
        <Plus size={18} />
        Add Lead
      </button>

    </div>
  );
}