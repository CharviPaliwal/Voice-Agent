import Logo from "./Logo";
import NavItem from "./NavItem";
import { navigation } from "@/constants/navigation";

export default function Sidebar() {
  return (
    <aside
      className="
      m-4
      flex
      h-[calc(100vh-2rem)]
      flex-shrink-0
      w-72
      flex-col
      rounded-3xl
      border
      border-white/20
      bg-white/70
      p-6
      shadow-xl
      backdrop-blur-xl
    "
    >
      <Logo />

      <nav className="mt-10 flex flex-col gap-2">
        {navigation.map((item) => (
          <NavItem key={item.href} {...item} />
        ))}
      </nav>

      <div className="mt-auto pt-6">
        <div className="rounded-2xl bg-slate-100 p-4">
          <p className="text-sm font-medium">
            Sarah AI
          </p>

          <p className="text-xs text-slate-500">
            Connected
          </p>
        </div>
      </div>
    </aside>
  );
}