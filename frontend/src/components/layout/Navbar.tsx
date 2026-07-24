import { Bell, Search } from "lucide-react";

export default function Navbar() {
  return (
    <header className="mx-4 mt-4 flex h-20 items-center justify-between rounded-3xl border border-white/20 bg-white/70 px-8 shadow-lg backdrop-blur-xl">
      <div>
        <p className="text-sm text-slate-500">
          Welcome Back
        </p>

        <h1 className="text-2xl font-bold">
          Good Evening 👋
        </h1>
      </div>

      <div className="flex items-center gap-4">
        <div className="flex items-center gap-2 rounded-xl bg-slate-100 px-4 py-2">
          <Search className="h-4 w-4 text-slate-500" />
          <span className="text-sm text-slate-500">
            Search...
          </span>
        </div>

        <button className="rounded-xl bg-slate-100 p-3">
          <Bell className="h-5 w-5" />
        </button>
      </div>
    </header>
  );
}