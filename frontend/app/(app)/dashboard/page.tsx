import { Card } from "@/components/ui/card";
import { MetricCard } from "../components/metric-card";

const highlights = [
  { label: "Créditos activos", value: "128", trend: "+12% este mes" },
  { label: "Mora en cartera", value: "$18,450", trend: "-3% semanal" },
  { label: "Pagos recibidos", value: "$42,300", trend: "+8% semanal" },
  { label: "Stock disponible", value: "346 uds", trend: "En 5 sucursales" }
];

export default function DashboardPage() {
  return (
    <div className="space-y-8">
      <section className="grid gap-6 md:grid-cols-2 xl:grid-cols-4">
        {highlights.map((item) => (
          <MetricCard key={item.label} {...item} />
        ))}
      </section>
      <section className="grid gap-6 lg:grid-cols-[2fr_1fr]">
        <Card>
          <h3 className="text-lg font-semibold mb-4">Resumen operativo</h3>
          <div className="grid gap-4 md:grid-cols-2">
            {[
              "Saldos por sucursal",
              "Clientes por estado",
              "Recaudación semanal",
              "Top productos financiados"
            ].map((label) => (
              <div key={label} className="rounded-2xl border border-white/10 p-4">
                <p className="text-sm text-muted">{label}</p>
                <p className="text-2xl font-semibold mt-2">Próximamente</p>
              </div>
            ))}
          </div>
        </Card>
        <Card>
          <h3 className="text-lg font-semibold mb-4">Alertas inteligentes</h3>
          <ul className="space-y-4 text-sm text-muted">
            <li>12 clientes con cuota vencida en los últimos 7 días.</li>
            <li>3 sucursales con inventario crítico en motocicletas.</li>
            <li>Se detectaron 5 pagos parciales pendientes de conciliación.</li>
          </ul>
        </Card>
      </section>
    </div>
  );
}
