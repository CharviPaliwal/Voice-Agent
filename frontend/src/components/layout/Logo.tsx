import { Building2 } from "lucide-react";

export default function Logo() {
  return (
    <div className="flex items-center gap-4">
      <div className="flex h-12 w-12 items-center justify-center rounded-2xl bg-blue-600 text-white shadow-lg">
        <Building2 className="h-6 w-6" />
      </div>

      <div>
        <h2 className="font-bold text-lg">Sarah AI</h2>
        <p className="text-sm text-slate-500">
          Sales Intelligence
        </p>
      </div>
    </div>
  );
}