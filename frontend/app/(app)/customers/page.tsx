import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";

const customers = [
  { name: "María Rodríguez", id: "0102030405", phone: "099 555 0001", status: "Al día" },
  { name: "Luis Herrera", id: "0102030406", phone: "099 555 0002", status: "Vencido" },
  { name: "Andrea Vega", id: "0102030407", phone: "099 555 0003", status: "En seguimiento" }
];

export default function CustomersPage() {
  return (
    <div className="space-y-6">
      <Card className="flex items-center justify-between">
        <div>
          <h3 className="text-lg font-semibold">Clientes</h3>
          <p className="text-sm text-muted">Gestión de datos, referencias y codeudores.</p>
        </div>
        <Button>Nuevo cliente</Button>
      </Card>
      <Card>
        <table className="w-full text-sm">
          <thead className="text-muted">
            <tr>
              <th className="text-left pb-3">Cliente</th>
              <th className="text-left pb-3">Cédula</th>
              <th className="text-left pb-3">Celular</th>
              <th className="text-left pb-3">Estado</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-white/5">
            {customers.map((customer) => (
              <tr key={customer.id}>
                <td className="py-3">{customer.name}</td>
                <td className="py-3">{customer.id}</td>
                <td className="py-3">{customer.phone}</td>
                <td className="py-3">
                  <span className="rounded-full bg-white/10 px-3 py-1 text-xs">{customer.status}</span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </Card>
    </div>
  );
}
