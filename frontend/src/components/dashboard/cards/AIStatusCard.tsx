import {
  Activity,
  Bot,
  Database,
  Phone,
  Wifi,
} from "lucide-react";

function Row({
  icon,
  title,
  value,
}: {
  icon: React.ReactNode;
  title: string;
  value: string;
}) {
  return (
    <div className="flex items-center justify-between">
      <div className="flex items-center gap-3">
        {icon}
        <span>{title}</span>
      </div>

      <span className="font-semibold">
        {value}
      </span>
    </div>
  );
}

export default function AIStatusCard() {
  return (
    <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-sm">
      <div className="mb-6 flex items-center gap-3">
        <Bot className="h-7 w-7 text-blue-600" />

        <div>
          <h2 className="font-semibold">
            Sarah AI
          </h2>

          <p className="text-sm text-green-600">
            ● Connected
          </p>
        </div>
      </div>

      <div className="space-y-4">
        <Row
          icon={<Phone className="h-5 w-5" />}
          title="Today's Calls"
          value="0"
        />

        <Row
          icon={<Activity className="h-5 w-5" />}
          title="Active Calls"
          value="0"
        />

        <Row
          icon={<Database className="h-5 w-5" />}
          title="Knowledge Base"
          value="Ready"
        />

        <Row
          icon={<Wifi className="h-5 w-5" />}
          title="Latency"
          value="--"
        />
      </div>
    </div>
  );
}