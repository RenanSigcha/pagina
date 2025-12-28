import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";

const credits = [
  { customer: "María Rodríguez", amount: "$1,200", term: "12 meses", status: "Activo" },
  { customer: "Luis Herrera", amount: "$850", term: "9 meses", status: "Vencido" },
  { customer: "Andrea Vega", amount: "$2,150", term: "15 meses", status: "Activo" }
];

export default function CreditsPage() {
  return (
    <div className="space-y-6">
      <Card className="flex items-center justify-between">
        <div>
          <h3 className="text-lg font-semibold">Créditos</h3>
          <p className="text-sm text-muted">Gestión de cartera y amortizaciones.</p>
        </div>
        <Button>Nuevo crédito</Button>
      </Card>
      <Card>
        <table className="w-full text-sm">
          <thead className="text-muted">
            <tr>
              <th className="text-left pb-3">Cliente</th>
              <th className="text-left pb-3">Monto</th>
              <th className="text-left pb-3">Plazo</th>
              <th className="text-left pb-3">Estado</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-white/5">
            {credits.map((credit) => (
              <tr key={credit.customer}>
                <td className="py-3">{credit.customer}</td>
                <td className="py-3">{credit.amount}</td>
                <td className="py-3">{credit.term}</td>
                <td className="py-3">
                  <span className="rounded-full bg-white/10 px-3 py-1 text-xs">{credit.status}</span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </Card>
    </div>
  );
}
