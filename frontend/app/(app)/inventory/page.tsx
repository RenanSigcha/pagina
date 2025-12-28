import { Card } from "@/components/ui/card";
import { Button } from "@/components/ui/button";

const inventory = [
  { product: "Refrigeradora Frost", branch: "Matriz", quantity: 12 },
  { product: "Moto Urban 125", branch: "Sucursal Norte", quantity: 4 },
  { product: "Televisor 55''", branch: "Matriz", quantity: 18 }
];

export default function InventoryPage() {
  return (
    <div className="space-y-6">
      <Card className="flex items-center justify-between">
        <div>
          <h3 className="text-lg font-semibold">Inventario</h3>
          <p className="text-sm text-muted">Stock por sucursal y alertas de reposición.</p>
        </div>
        <Button>Ajustar stock</Button>
      </Card>
      <Card>
        <table className="w-full text-sm">
          <thead className="text-muted">
            <tr>
              <th className="text-left pb-3">Producto</th>
              <th className="text-left pb-3">Sucursal</th>
              <th className="text-left pb-3">Cantidad</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-white/5">
            {inventory.map((item) => (
              <tr key={`${item.product}-${item.branch}`}>
                <td className="py-3">{item.product}</td>
                <td className="py-3">{item.branch}</td>
                <td className="py-3">{item.quantity}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </Card>
    </div>
  );
}
