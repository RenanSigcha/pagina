import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";

const payments = [
  { customer: "María Rodríguez", amount: "$120", method: "Transferencia", status: "Aplicado" },
  { customer: "Luis Herrera", amount: "$80", method: "Efectivo", status: "Pendiente" },
  { customer: "Andrea Vega", amount: "$150", method: "POS", status: "Aplicado" }
];

export default function PaymentsPage() {
  return (
    <div className="space-y-6">
      <Card className="flex items-center justify-between">
        <div>
          <h3 className="text-lg font-semibold">Pagos</h3>
          <p className="text-sm text-muted">Registro de cobranzas y conciliaciones.</p>
        </div>
        <Button>Registrar pago</Button>
      </Card>
      <Card>
        <table className="w-full text-sm">
          <thead className="text-muted">
            <tr>
              <th className="text-left pb-3">Cliente</th>
              <th className="text-left pb-3">Monto</th>
              <th className="text-left pb-3">Método</th>
              <th className="text-left pb-3">Estado</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-white/5">
            {payments.map((payment) => (
              <tr key={payment.customer}>
                <td className="py-3">{payment.customer}</td>
                <td className="py-3">{payment.amount}</td>
                <td className="py-3">{payment.method}</td>
                <td className="py-3">
                  <span className="rounded-full bg-white/10 px-3 py-1 text-xs">{payment.status}</span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </Card>
    </div>
  );
}
