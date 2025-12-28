"use client";

import Link from "next/link";
import { usePathname, useRouter } from "next/navigation";

import { Button } from "@/components/ui/button";
import { roleLabels, roleVisibility } from "@/lib/roles";
import { useAuth } from "./auth-provider";

const navItems = [
  { key: "dashboard", label: "Dashboard", href: "/dashboard" },
  { key: "customers", label: "Clientes", href: "/customers" },
  { key: "products", label: "Productos", href: "/products" },
  { key: "inventory", label: "Inventario", href: "/inventory" },
  { key: "credits", label: "Créditos", href: "/credits" },
  { key: "payments", label: "Pagos", href: "/payments" },
  { key: "reports", label: "Reportes", href: "/reports" }
];

export function AppShell({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();
  const router = useRouter();
  const { role, logout } = useAuth();

  const visibleItems = role ? roleVisibility[role] : [];

  return (
    <div className="min-h-screen grid grid-cols-[280px_1fr]">
      <aside className="glass m-6 rounded-3xl p-6 flex flex-col gap-6">
        <div>
          <p className="text-xs uppercase tracking-[0.3em] text-muted">Credito Nova</p>
          <h2 className="text-xl font-semibold mt-2">Panel Principal</h2>
          <p className="text-sm text-muted mt-1">Rol: {role ? roleLabels[role] : "Invitado"}</p>
        </div>
        <nav className="flex flex-col gap-2">
          {navItems
            .filter((item) => visibleItems.includes(item.key))
            .map((item) => {
              const active = pathname === item.href;
              return (
                <Link
                  key={item.key}
                  href={item.href}
                  className={`rounded-2xl px-4 py-2 text-sm transition ${
                    active ? "bg-white/10" : "hover:bg-white/5"
                  }`}
                >
                  {item.label}
                </Link>
              );
            })}
        </nav>
        <div className="mt-auto">
          <Button
            variant="ghost"
            className="w-full justify-center"
            onClick={() => {
              logout();
              router.push("/login");
            }}
          >
            Cerrar sesión
          </Button>
        </div>
      </aside>
      <main className="p-10">
        <header className="flex items-center justify-between mb-8">
          <div>
            <h1 className="text-3xl font-semibold">{navItems.find((i) => i.href === pathname)?.label}</h1>
            <p className="text-muted text-sm mt-1">Plataforma unificada de crédito y cobranza.</p>
          </div>
          <Button variant="secondary">Sincronizar</Button>
        </header>
        {children}
      </main>
    </div>
  );
}
