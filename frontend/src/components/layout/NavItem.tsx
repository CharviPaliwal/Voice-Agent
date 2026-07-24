import { NavLink } from "react-router-dom";
import type { LucideIcon } from "lucide-react";

interface NavItemProps {
  title: string;
  href: string;
  icon: LucideIcon;
}

export default function NavItem({
  title,
  href,
  icon: Icon,
}: NavItemProps) {
  return (
    <NavLink
      to={href}
      className={({ isActive }) =>
        `
        group flex items-center gap-3 rounded-2xl px-4 py-3
        transition-all duration-200
        ${
          isActive
            ? "bg-blue-50 text-blue-600 shadow-sm"
            : "text-slate-600 hover:bg-slate-100 hover:text-slate-900"
        }
      `
      }
    >
      <Icon className="h-5 w-5 transition-transform duration-200 group-hover:translate-x-1" />

      <span className="font-medium">{title}</span>
    </NavLink>
  );
}