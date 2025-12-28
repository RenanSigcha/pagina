import { Card } from "@/components/ui/card";

const reports = [
  { title: "Créditos activos", description: "Listado consolidado por sucursal" },
  { title: "Créditos vencidos", description: "Alertas por rango de mora" },
  { title: "Pagos por fecha", description: "Ingresos y conciliaciones" },
  { title: "Estado de cuenta", description: "Detalle por cliente" }
];

export default function ReportsPage() {
  return (
    <div className="space-y-6">
      <Card>
        <h3 className="text-lg font-semibold">Reportes</h3>
        <p className="text-sm text-muted">Visión operativa y financiera en tiempo real.</p>
      </Card>
      <div className="grid gap-6 md:grid-cols-2">
        {reports.map((report) => (
          <Card key={report.title}>
            <h4 className="text-base font-semibold">{report.title}</h4>
            <p className="text-sm text-muted mt-2">{report.description}</p>
          </Card>
        ))}
      </div>
    </div>
  );
}
