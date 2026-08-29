import { NavLink } from "react-router-dom";
import type { LucideIcon } from "lucide-react";

interface NavItemProps {
  title: string;
  href: string;
  icon: LucideIcon;
  compact?: boolean;
}

export default function NavItem({
  title,
  href,
  icon: Icon,
  compact = false,
}: NavItemProps) {
  return (
    <NavLink
      to={href}
      className={({ isActive }) =>
        `
        group relative flex items-center gap-3 rounded-xl px-3 py-2.5
        transition-all duration-200 focus-ring
        ${
          isActive
            ? "bg-white/[0.12] text-white shadow-sm shadow-slate-950/20 before:absolute before:-left-3 before:h-5 before:w-1 before:rounded-r-full before:bg-blue-400"
            : "text-slate-400 hover:bg-white/[0.07] hover:text-white"
        }
      `
      }
      title={compact ? title : undefined}
    >
      <Icon className="h-5 w-5 shrink-0 transition-transform duration-200 group-hover:scale-110" />

      {!compact && <span className="font-medium">{title}</span>}
    </NavLink>
  );
}
